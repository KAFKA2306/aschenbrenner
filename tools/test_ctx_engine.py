#!/usr/bin/env python3
"""Unit tests for tools/knowledge.py: positive, negative, as_of, transfer."""
from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import knowledge


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


class CtxEngineTests(unittest.TestCase):
    def test_negative_future_event_excluded(self) -> None:
        seeds = {
            "themes": [{"theme_id": "t1", "rank": "1", "title": "Test Theme", "status": "exploring", "evidence_status": "unverified"}],
            "theme_distribution": [],
            "theme_stack_roles": [],
            "theme_observables": [],
            "theme_falsifiers": [],
            "theme_bet_links": [],
            "evidence_events": [
                {"event_id": "ev_old", "theme_id": "t1", "published_at": "2026-11-01", "summary": "past fact"},
                {"event_id": "ev_future", "theme_id": "t1", "published_at": "2026-12-01", "summary": "future leak"},
            ],
            "upstream_data_gaps": [],
        }
        pack = knowledge._build_pack(seeds, "t1", as_of=date(2026, 11, 15))
        assert pack is not None
        ids = [e["event_id"] for e in pack["evidence_events"]]
        self.assertEqual(ids, ["ev_old"])
        self.assertEqual(pack["excluded_future_count"], 1)

    def test_negative_missing_required_col_fails_exit_1(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _write_csv(d / "themes.csv", ["theme_id", "title"], [{"theme_id": "t1", "title": "No rank"}])
            code, report = knowledge._evaluate_synthetic_case(d)
            self.assertEqual(code, 1)
            self.assertEqual(report["status"], "invalid")

    def test_negative_missing_dir_exit_2(self) -> None:
        code, report = knowledge._evaluate_synthetic_case(Path("/nonexistent/path/xyz123"))
        self.assertEqual(code, 2)
        self.assertEqual(report["status"], "error")

    def test_negative_missing_falsifier_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _write_csv(d / "themes.csv", ["theme_id", "rank", "title"], [{"theme_id": "t1", "rank": "1", "title": "T1"}])
            code, report = knowledge._evaluate_synthetic_case(d)
            self.assertEqual(code, 1)
            self.assertIn("falsifier", " ".join(report["errors"]))

    def test_positive_complete_theme_promotes_without_hold_stickiness(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _write_csv(d / "themes.csv", ["theme_id", "rank", "title"], [{"theme_id": "synth-pos", "rank": "1", "title": "Synthetic Positive"}])
            _write_csv(d / "theme_falsifiers.csv", ["theme_id", "falsifier_id", "condition", "status"], [
                {"theme_id": "synth-pos", "falsifier_id": "f1", "condition": "Margin drops below 20%", "status": "active"},
            ])
            _write_csv(d / "theme_distribution.csv", ["theme_id", "surviving_moat"], [
                {"theme_id": "synth-pos", "surviving_moat": "Installed fleet + safety cert"},
            ])
            _write_csv(d / "theme_observables.csv", ["theme_id", "observable_id", "evidence_status", "unit", "next_primary_source"], [
                {"theme_id": "synth-pos", "observable_id": "o1", "evidence_status": "confirmed", "unit": "USD/kWh", "next_primary_source": "https://example.com/10-K"},
            ])
            code, report = knowledge._evaluate_synthetic_case(d)
            self.assertEqual(code, 0)
            self.assertEqual(report["status"], "valid")
            self.assertEqual(report["promoted"], ["synth-pos"])

    def test_transfer_zero_code_change_new_theme(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _write_csv(d / "themes.csv", ["theme_id", "rank", "title"], [{"theme_id": "space-laser-relay", "rank": "6", "title": "Space Laser Relay"}])
            _write_csv(d / "theme_falsifiers.csv", ["theme_id", "falsifier_id", "condition", "status"], [
                {"theme_id": "space-laser-relay", "falsifier_id": "f1", "condition": "LEO launch cost rises >2x", "status": "active"},
            ])
            code, report = knowledge._evaluate_synthetic_case(d)
            self.assertEqual(code, 0)
            self.assertEqual(report["themes"], ["space-laser-relay"])

    def test_live_seeds_map_pack_actions(self) -> None:
        seeds = knowledge._load_seeds()
        m = knowledge._build_map(seeds)
        self.assertGreaterEqual(m["counts"]["themes"], 1)
        first_id = m["themes"][0]["theme_id"]
        p = knowledge._build_pack(seeds, first_id, as_of=date(2026, 11, 24))
        self.assertIsNotNone(p)
        acts = knowledge._build_actions(seeds, limit=5)
        self.assertGreaterEqual(len(acts), 1)
        self.assertIn("bucket", acts[0])


if __name__ == "__main__":
    unittest.main()
