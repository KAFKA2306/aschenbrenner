import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.cycle_runner import run


class CycleRunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.source = self.root / "source.txt"
        self.source.write_text("first", encoding="utf-8")

    def tearDown(self): self.tmp.cleanup()

    def call(self, key="run-1", crash=False):
        return run(self.root / "state", str(self.source), "source-a", key, "2026-12-29", crash)

    def test_new_then_unchanged_has_single_notification_checkpoint(self):
        first = self.call()
        self.assertEqual(first["status"], "new")
        second = self.call("run-2")
        self.assertEqual(second["status"], "unchanged")
        self.assertEqual(second["decision_count"], 1)
        self.assertEqual(second["notification_count"], 1)
        self.assertEqual(first["model_calls"], second["model_calls"], 0)

    def test_crash_resume_is_idempotent(self):
        with self.assertRaisesRegex(RuntimeError, "simulated crash"):
            self.call(crash=True)
        resumed = self.call()
        self.assertEqual(resumed["decision_count"], 1)
        self.assertEqual(resumed["notification_count"], 1)
        self.assertEqual(len(json.loads((self.root / "state/checkpoints.json").read_text())), 1)

    def test_fetch_failed_preserves_watch_hash_and_does_not_notify(self):
        self.call()
        state_file = self.root / "state/source-state.json"
        old = json.loads(state_file.read_text())["sources"][str(self.source)][-1]["sha256"]
        with patch("tools.source_watch.fetch", side_effect=OSError("offline")):
            failed = self.call("run-failed")
        self.assertEqual(failed["status"], "fetch_failed")
        self.assertEqual(failed["notification_count"], 1)
        self.assertEqual(json.loads(state_file.read_text())["sources"][str(self.source)][-1]["sha256"], old)
        self.assertEqual(failed["model_calls"], 0)


if __name__ == "__main__": unittest.main()
