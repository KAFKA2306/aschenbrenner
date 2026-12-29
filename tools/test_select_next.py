import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import knowledge


class SelectNextTests(unittest.TestCase):
    def test_precedence_deadline_order_and_id_tiebreak(self):
        seeds = {"themes": [
            {"theme_id": "rank2", "rank": "2", "decision_cutoff": "2026-12-01"},
            {"theme_id": "rank1", "rank": "1", "decision_cutoff": "2027-01-01"},
            {"theme_id": "same", "rank": "1", "decision_cutoff": "2026-12-29"},
        ], "theme_observables": [
            {"observable_id": "overdue", "theme_id": "rank2"},
            {"observable_id": "future", "theme_id": "rank1"},
            {"observable_id": "z", "theme_id": "same"},
            {"observable_id": "a", "theme_id": "same"},
        ], "review_lifecycles": []}
        result = knowledge._select_next(seeds, date(2026, 12, 29))
        self.assertEqual(result["selected"]["id"], "a")
        self.assertEqual(result["selected"]["rank"], 1)
        self.assertEqual(result["losers"][0]["id"], "z")
        self.assertEqual(result["losers"][1]["id"], "future")
        self.assertTrue(result["losers"][1]["is_overdue"] is False)
        self.assertEqual(result["losers"][2]["id"], "overdue")

    def test_robot_observation_and_cli_repeat_are_deterministic(self):
        seed = knowledge._load_seeds()
        row = next(r for r in seed["theme_observables"] if r["observable_id"] == "robot-t16-joint-insourcing-boundary")
        isolated = {"themes": [next(t for t in seed["themes"] if t["theme_id"] == row["theme_id"])], "theme_observables": [row], "review_lifecycles": []}
        self.assertEqual(knowledge._select_next(isolated, date(2026, 12, 29))["selected"]["id"], row["observable_id"])
        with tempfile.TemporaryDirectory() as td:
            overlay = Path(td) / "overlay.json"
            overlay.write_text(json.dumps({"theme_observables": [row], "review_lifecycles": [{"theme_id": "robot-intelligence", "question_id": "cash-before-obsolescence", "due_date": "2026-12-01"}]}), encoding="utf-8")
            cmd = [sys.executable, str(Path(__file__).with_name("knowledge.py")), "select-next", "--as-of", "2026-12-29", "--overlay", str(overlay), "--json"]
            a = subprocess.check_output(cmd)
            b = subprocess.check_output(cmd)
            self.assertEqual(a, b)
            self.assertIn(b"robot-t16-joint-insourcing-boundary", a)
            ids = [json.loads(a)["selected"]["id"]] + [item["id"] for item in json.loads(a)["losers"]]
            self.assertIn("robot-t16-joint-insourcing-boundary", ids)
            self.assertIn("cash-before-obsolescence", ids)


if __name__ == "__main__":
    unittest.main()
