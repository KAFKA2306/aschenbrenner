import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).with_name("decision_history.py")


class DecisionHistoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.store = Path(self.temp.name) / "nested" / "history.jsonl"

    def tearDown(self):
        self.temp.cleanup()

    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True, text=True,
        )

    def record(self, version=1, **overrides):
        values = {
            "--store": str(self.store), "--decision-id": "decision-a",
            "--subject-id": "subject-a", "--version": str(version),
            "--as-of": "2026-10-08" if version == 1 else "2026-12-29",
            "--prior-judgment": "prior", "--new-judgment": f"judgment-{version}",
            "--reason": f"reason-{version}", "--source-url": f"https://example.test/{version}",
            "--source-hash": f"hash-{version}", "--next-observation": f"observe-{version}",
        }
        values.update(overrides)
        args = ["record-decision"]
        for key, value in values.items():
            args.extend([key, value])
        return self.run_cli(*args)

    def test_append_only_keeps_first_line_unchanged(self):
        self.assertEqual(self.record().returncode, 0)
        first_line = self.store.read_bytes().splitlines()[0]
        self.assertEqual(self.record(2, **{"--supersedes-version": "1"}).returncode, 0)
        self.assertEqual(self.store.read_bytes().splitlines()[0], first_line)
        self.assertEqual(len(self.store.read_text(encoding="utf-8").splitlines()), 2)

    def test_rejects_duplicate_version(self):
        self.assertEqual(self.record().returncode, 0)
        result = self.record()
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("already exists", result.stderr)

    def test_rejects_version_below_one(self):
        result = self.record(0)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("version must be at least 1", result.stderr)
        self.assertFalse(self.store.exists())

    def test_rejects_invalid_supersedes_version(self):
        result = self.record(2, **{"--supersedes-version": "1"})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("not registered", result.stderr)
        self.assertFalse(self.store.exists())
        self.assertEqual(self.record().returncode, 0)
        result = self.record(2, **{"--supersedes-version": "2"})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("less than version", result.stderr)

    def test_rejects_empty_required_field(self):
        result = self.record(**{"--reason": "   "})
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("reason must not be empty", result.stderr)
        self.assertFalse(self.store.exists())

    def test_replay_as_of_reconstructs_reason_source_and_next_observation(self):
        self.assertEqual(self.record().returncode, 0)
        self.assertEqual(self.record(2, **{"--supersedes-version": "1"}).returncode, 0)
        result = self.run_cli(
            "replay-decision", "--store", str(self.store), "--decision-id", "decision-a",
            "--as-of", "2026-10-08",
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        self.assertEqual(len(output["versions"]), 1)
        self.assertEqual(output["versions"][0]["reason"], "reason-1")
        self.assertEqual(output["versions"][0]["source_url"], "https://example.test/1")
        self.assertEqual(output["versions"][0]["next_observation"], "observe-1")

    def test_affected_by_revision_reports_later_version(self):
        self.assertEqual(self.record().returncode, 0)
        self.assertEqual(self.record(2, **{"--supersedes-version": "1"}).returncode, 0)
        result = self.run_cli(
            "affected-by-revision", "--store", str(self.store), "--source-hash", "hash-1"
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        output = json.loads(result.stdout)
        self.assertEqual(len(output), 1)
        self.assertEqual(output[0]["record"]["version"], 1)
        self.assertTrue(output[0]["has_later_version"])
        self.assertEqual(output[0]["later_versions"], [2])


if __name__ == "__main__":
    unittest.main()
