"""Review a maintenance-only branch before opening a draft PR. Never runs proposed code."""
import argparse
import ast
import re
import subprocess
from pathlib import Path

REPO = "mayastraglobal-ui/crypto-signal-agent"
ALLOWED = {"engine/autonomy.py", "engine/field_trials.py"}
TEST = re.compile(r"tests/test_maintenance_[a-z0-9_]{1,48}\.py")
BRANCH = re.compile(r"ai-maintenance/[a-z0-9-]{1,52}")


def check_files(changes):
    """Entire diff, excluding no paths. Only existing monitors and new regression tests."""
    if not 2 <= len(changes) <= 4:
        raise ValueError("Expected a small repair with a new test")
    code = test = False
    for status, path, mode, body in changes:
        if mode != "100644" or len(body.encode()) > 40000:
            raise ValueError("Unsupported mode or file size")
        tree = ast.parse(body, filename=path)
        if path in ALLOWED and status == "M":
            code = True
        elif TEST.fullmatch(path) and status == "A":
            if not any(isinstance(n, ast.FunctionDef) and n.name.startswith("test_") for n in ast.walk(tree)):
                raise ValueError("A regression test is required")
            test = True
        else:
            raise ValueError("Outside maintenance scope")
    if not (code and test):
        raise ValueError("Expected monitor repair and regression test")


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True, timeout=30).stdout.strip()


def inspect(branch):
    if not BRANCH.fullmatch(branch):
        raise ValueError("Expected ai-maintenance/<case>")
    base = "refs/remotes/origin/main"
    target = "refs/remotes/origin/" + branch
    sha = git("rev-parse", "--verify", target)
    common = git("merge-base", base, sha)
    if git("rev-list", "--count", common + ".." + sha) != "1":
        raise ValueError("Use one isolated commit per proposal")
    changes = []
    total = 0
    for row in git("diff", "--numstat", "--no-renames", common, sha).splitlines():
        add, remove, path = row.split("\t")
        total += int(add) + int(remove)
        if total > 240 or not (path in ALLOWED or TEST.fullmatch(path)):
            raise ValueError("Unexpected path or patch too large")
        if git("diff", "--name-only", common, base, "--", path):
            raise ValueError("Target file changed on main")
        status = git("diff", "--name-status", common, sha, "--", path).split("\t")[0]
        mode = git("ls-tree", sha, "--", path).split(" ")[0]
        changes.append((status, path, mode, git("show", sha + ":" + path)))
    check_files(changes)
    return sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("branch")
    parser.add_argument("--draft", action="store_true")
    args = parser.parse_args()
    sha = inspect(args.branch)
    print("Scope checked", sha)
    if not args.draft:
        return
    ref = "refs/heads/" + args.branch
    remote = subprocess.check_output(["gh", "api", f"repos/{REPO}/git/{ref.replace('refs/', 'ref/', 1)}",
                                      "--jq", ".object.sha"], text=True, timeout=30).strip()
    if remote != sha:
        raise ValueError("Recheck remote head")
    body = (f"Maintenance proposal at {sha}. Review the failing example and fix in the commit. "
            "Scope checks only. Require independent review and passing CI before any merge.")
    subprocess.run(["gh", "pr", "create", "--repo", REPO, "--draft", "--base", "main", "--head", args.branch,
                    "--title", "Review monitor repair " + args.branch.split("/")[1], "--body", body],
                   check=True, timeout=60)


if __name__ == "__main__":
    main()
