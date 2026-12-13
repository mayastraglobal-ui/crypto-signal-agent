"""Exercise the real notification state machine with both Gmail sockets mocked."""
import io
import os
import smtplib
import ssl
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import notify as n  # noqa: E402

MAIL = dict(subject="Weekly report", text="Report", html="<p>Report</p>")


class Delivery(unittest.TestCase):
    def setUp(self):
        root = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(mock.patch.dict(os.environ, GMAIL_USER="sender@example.invalid",
                                          GMAIL_APP_PASSWORD="fake-password", ALERT_TO="", DRY_RUN=""))
        self.enterContext(mock.patch.multiple(n, REPORTS=root, OWNER="scan",
                                              WEEKLY_SENT=os.path.join(root, "week.json"),
                                              BRAIN_SENT=os.path.join(root, "brain.json"),
                                              FALLBACK_SENT=os.path.join(root, "scan.json")))
        self.output = self.enterContext(redirect_stdout(io.StringIO()))
        self.primary = self.enterContext(mock.patch.object(smtplib, "SMTP_SSL"))
        self.backup = self.enterContext(mock.patch.object(smtplib, "SMTP"))
        self.history = n.rp("email_failed_scan.json")

    def test_connection_closed_before_submission_uses_verified_tls(self):
        self.primary.return_value.login.side_effect = smtplib.SMTPServerDisconnected("closed")
        self.assertTrue(n.send_mail(MAIL))
        self.primary.return_value.close.assert_called_once()
        self.primary.return_value.send_message.assert_not_called()
        self.assertEqual(self.backup.call_args.args, ("smtp.gmail.com", 587))
        server = self.backup.return_value
        self.assertEqual([c[0] for c in server.method_calls], ["starttls", "login", "send_message", "close"])
        context = server.starttls.call_args.kwargs["context"]
        self.assertTrue(context.check_hostname)
        self.assertEqual(context.verify_mode, ssl.CERT_REQUIRED)
        self.assertFalse(os.path.exists(self.history))

    def test_both_routes_fail_without_exposing_credentials(self):
        self.primary.side_effect = TimeoutError("fake-password")
        self.backup.return_value.starttls.side_effect = smtplib.SMTPNotSupportedError("fake-password")
        self.assertFalse(n.send_mail(MAIL))
        self.backup.return_value.login.assert_not_called()
        rows = n.load(self.history, [])
        self.assertIn("587 STARTTLS", rows[0]["error"])
        self.assertIn("::warning::Gmail 465 connect", self.output.getvalue())
        self.assertNotIn("fake-password", str(rows) + self.output.getvalue())

    def test_no_auth_retry_or_certificate_bypass(self):
        self.primary.return_value.login.side_effect = smtplib.SMTPAuthenticationError(535, b"refused")
        with self.assertRaises(smtplib.SMTPAuthenticationError):
            n.send_mail(MAIL)
        for err in [ssl.SSLCertVerificationError(), smtplib.SMTPConnectError(554, b"refused")]:
            self.primary.side_effect = err
            self.assertFalse(n.send_mail(MAIL))
        self.backup.assert_not_called()

    def test_uncertain_submission_does_not_resend_on_another_port(self):
        self.primary.return_value.send_message.side_effect = smtplib.SMTPServerDisconnected("closed")
        self.assertFalse(n.send_mail(MAIL))
        self.assertIn("465 submit", n.load(self.history, [])[0]["error"])
        self.backup.assert_not_called()

    def test_disconnect_after_acceptance_keeps_success(self):
        self.primary.return_value.close.side_effect = OSError()
        self.assertTrue(n.send_mail(MAIL))
        self.backup.assert_not_called()

    def test_weekly_only_marked_after_success_and_recovery_notice_once(self):
        self.primary.side_effect = TimeoutError()
        self.backup.side_effect = TimeoutError()
        with mock.patch.object(n, "weekly_mail", return_value=MAIL), mock.patch.object(
                n, "latest", return_value={"weekly": {"week": "2026-W50"}}):
            n.weekly_email()
            self.assertFalse(os.path.exists(n.WEEKLY_SENT))
            self.primary.side_effect = None
            n.weekly_email()
            n.weekly_email()
        self.assertEqual(n.load(n.WEEKLY_SENT, {}), {"week": "2026-W50"})
        self.assertEqual(self.primary.return_value.send_message.call_count, 2)
        self.assertEqual(n.load(self.history, None), [])

    def test_setup_sends_one_message_and_keeps_history_before_install(self):
        history = [dict(utc="2026-12-13 04:13", subject="Weekly", error="closed")]
        n.save(self.history, history)
        with mock.patch.object(sys, "argv", ["notify.py", "test"]), mock.patch.dict(
                sys.modules, {"numpy": None, "engine.btcharts": None}):
            n.main()
        self.primary.return_value.send_message.assert_called_once()
        self.assertEqual(n.load(self.history, []), history)

    def test_recovery_login_failure_does_not_undo_original_delivery(self):
        history = [dict(utc="2026-12-13 04:13", subject="Weekly", error="closed")]
        n.save(self.history, history)
        self.primary.return_value.login.side_effect = [None, smtplib.SMTPAuthenticationError(535, b"refused")]
        self.assertTrue(n.send_mail(MAIL))
        self.assertEqual(n.load(self.history, []), history)
        self.primary.return_value.send_message.assert_called_once()

    def test_late_brain_file_after_scan_briefing_does_not_duplicate(self):
        n.save(n.FALLBACK_SENT, {"briefing": "2026-12-13"})
        result = n.rp("result.json")
        n.save(result, [dict(status="applied", branch="brain-briefing",
                             applied=["reports/claude/briefings/2026-12-13-0820.md"])])
        n.brain_email(result)
        self.primary.assert_not_called()


if __name__ == "__main__":
    unittest.main()
