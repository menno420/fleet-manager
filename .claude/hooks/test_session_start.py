"""Run with python -B .claude/hooks/test_session_start.py."""
import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import session_start as hook


class StartTest(unittest.TestCase):
    def run_hook(self, payload, root=None, session=None):
        output = io.StringIO()
        with patch.object(hook, "REPO", root or hook.REPO), \
                patch.object(hook, "SESSION_ROOT", session), \
                patch.object(hook.sys, "stdin", io.StringIO(payload)), \
                patch.object(hook, "_log") as log, contextlib.redirect_stdout(output):
            hook.main()
        return output.getvalue(), log.call_args.args[0]

    def test_routes(self):
        for source in ("startup", "clear", "unknown", "RESUME", 1, None,
                       "compact", "fork", "resume"):
            warm = source in ("compact", "fork", "resume")
            out, event = self.run_hook(json.dumps({"source": source}))
            self.assertEqual(event["cold"], not warm)
            self.assertEqual(event["missing"], [])
            self.assertIn("D-0044", out)
            self.assertNotIn("six mandatory", out)
            self.assertNotIn("read-only archive", out)
            if warm:
                self.assertIn("SESSION RESUMED", out)
                self.assertIn("holds", out)
            else:
                self.assertIn("Product work", out)
                self.assertIn("full estate review", out)
                self.assertIn("deferred indefinitely", out)
        self.assertIn("COLD ORIENTATION", self.run_hook("{}")[0])

    def test_rescue(self):
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "README.md").mkdir()
            for source in ("startup", "resume"):
                payload = json.dumps({"source": source})
                out, event = self.run_hook(payload, tmp, hook.REPO)
                self.assertEqual(len(event["missing"]), 8)
                self.assertIn("SESSION ROOT IS NOT", out)
                self.assertIn("8 orientation path(s)", out)
                self.assertEqual(out.count("MISSING AT THIS HEAD"),
                                 6 if source == "startup" else 0)
                out, event = self.run_hook(payload, session=tmp)
                self.assertEqual(event["missing"], [])
                self.assertIn("SESSION ROOT IS NOT", out)

    def test_invalid_input(self):
        for payload, reason in (("bad", "bad-stdin"), ("[]", "bad-payload")):
            out, event = self.run_hook(payload)
            self.assertEqual(out, "")
            self.assertEqual(event["skip"], reason)


if __name__ == "__main__":
    unittest.main()
