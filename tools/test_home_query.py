import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from tools.home_query import query


class HomeQueryTests(unittest.TestCase):
    def test_real_store_is_read_only_and_pending(self):
        store = Path("data/decision_history.jsonl")
        before = hashlib.sha256(store.read_bytes()).hexdigest()
        result = query(store, "robot-joint-bottleneck-2026q4", "2026-12-29")
        after = hashlib.sha256(store.read_bytes()).hexdigest()
        self.assertEqual(before, after)
        self.assertEqual(result["evaluation_status"], "未判定 / pending")
        self.assertIn("https://", result["source_url"])
        self.assertTrue(result["next_observation"])

    def test_watch_states_and_missing_id(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            store = root / "history.jsonl"
            store.write_text(json.dumps({"decision_id":"x","as_of":"2026-01-01","version":1,"prior_judgment":"a","new_judgment":"b","reason":"r","source_url":"u","next_observation":"n"})+"\n")
            for status in ("unchanged", "fetch_failed"):
                state = root / f"{status}.json"
                state.write_text(json.dumps({"status":status,"checked_at":"2026-12-29","last_success_at":"2026-12-28"}))
                result = query(store, "x", "2026-12-29", state)
                self.assertEqual(result["watch_state"]["status"], status)
            missing = query(store, "missing", "2026-12-29")
            self.assertEqual(missing["status"], "insufficient_evidence")


if __name__ == "__main__": unittest.main()
