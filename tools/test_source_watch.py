import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from tools.source_watch import check


class SourceWatchTests(unittest.TestCase):
    def test_state_transitions_preserve_history_and_never_call_model(self):
        with TemporaryDirectory() as directory:
            root = Path(directory)
            source = root / "document.txt"
            state = root / "state.json"
            source.write_text("version one", encoding="utf-8")

            first = check(str(source), state)
            self.assertEqual(first["status"], "new")
            self.assertTrue(first["should_analyze"])
            self.assertEqual(first["model_calls"], 0)

            unchanged = check(str(source), state)
            self.assertEqual(unchanged["status"], "unchanged")
            self.assertFalse(unchanged["should_analyze"])
            self.assertEqual(unchanged["model_calls"], 0)

            source.write_text("version two", encoding="utf-8")
            revised = check(str(source), state)
            self.assertEqual(revised["status"], "revised")
            self.assertEqual(revised["previous_sha256"], first["sha256"])
            self.assertTrue(revised["should_analyze"])

            source.unlink()
            failed = check(str(source), state)
            self.assertEqual(failed["status"], "fetch_failed")
            self.assertFalse(failed["should_analyze"])
            self.assertEqual(failed["previous_sha256"], revised["sha256"])
            self.assertEqual(failed["model_calls"], 0)
            records = json.loads(state.read_text(encoding="utf-8"))["sources"][str(source)]
            self.assertEqual([record["sha256"] for record in records], [first["sha256"], revised["sha256"]])


if __name__ == "__main__":
    unittest.main()
