"""Regression tests for GitHub Actions API access and strict audit outcomes."""
import io
import os
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch
from urllib.error import HTTPError

from scripts import check_companion_parity as parity


class CompanionParityTests(unittest.TestCase):
    def test_api_authentication_is_optional_for_local_runs(self):
        for token, expected in (("", None), ("test-value", "Bearer test-value")):
            with self.subTest(token=token), patch.dict(os.environ, GITHUB_TOKEN=token):
                with patch.object(parity.urllib.request, "urlopen", return_value=io.BytesIO(b"{}")) as fetch:
                    parity.request_json("https://api.github.com/repos/" + parity.APP_REPO)
                    request = fetch.call_args.args[0]
                    self.assertEqual(request.get_header("Authorization"), expected)

    def test_strict_audit_distinguishes_rate_limits_from_drift(self):
        limited = HTTPError("https://api.github.com", 403, "rate limit exceeded", {}, None)
        for result, status, code in ((limited, "INCOMPLETE", 1), (["changed"], "DRIFT", 1), ([], "PASS", 0)):
            with self.subTest(status=status), patch.dict(os.environ, GITHUB_STEP_SUMMARY=""):
                output = io.StringIO()
                with patch.object(parity, "audit", side_effect=[result]), redirect_stdout(output):
                    with patch.object(parity.sys, "argv", ["audit", "--role", "hacs"]):
                        self.assertEqual(parity.main(), code)
                self.assertIn("Companion parity " + status, output.getvalue())
