#!/usr/bin/env python3
"""Live-schema and synthetic tests for tools/knowledge.py."""
from __future__ import annotations

import csv
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import knowledge


def _write_csv(path: Path, fieldnames: tuple[str, ...] | list[str], rows: list[dict[str, str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(fieldnames))
        w.writeheader()
        for row in rows:
            w.writerow({k: row.get(k, "") for k in fieldnames})


class CtxEngineLiveAndContractTests(unittest.TestCase):
    def test_live_map_non_empty_names_and_nonzero_unverified(self) -> None:
        seeds = knowledge._load_seeds()
        m = knowledge._build_map(seeds)
        self.assertGreaterEqual(m["counts"]["themes"], 1)
        self.assertGreater(m["counts"]["hold_or_unverified"], 0)
        for t in m["themes"]:
            self.assertTrue(t["name"].strip(), f"empty name for {t['theme_id']}")
            self.assertTrue(t["status"].strip())
            self.assertTrue(t["decision_cutoff"].strip())
        self.assertIsNotNone(m["top_next_action"])

    def test_live_pack_robot_and_memory_complete(self) -> None:
        seeds = knowledge._load_seeds()
        for tid in ("robot-intelligence", "memory-and-inference-compute"):
            p = knowledge._build_pack(seeds, tid, as_of=date(2026, 11, 24))
            self.assertIsNotNone(p, f"missing pack for {tid}")
            assert p is not None
            self.assertTrue(p["target"]["name"].strip())
            self.assertTrue(p["target"]["big_shift"].strip())
            self.assertGreaterEqual(len(p["distribution"]), 1)
            d = p["distribution"][0]
            self.assertTrue(d["scarce_function"].strip())
            self.assertTrue(d["payer_and_paid_outcome"].strip())
            self.assertTrue(d["remaining_moat"].strip())
            self.assertGreaterEqual(len(p["causal_roles"]), 1)
            for r in p["causal_roles"]:
                self.assertTrue(r["stack_layer"].strip())
                self.assertTrue(r["role"].strip())
                self.assertTrue(r["mechanism"].strip())
            self.assertGreaterEqual(len(p["falsifiers"]), 1)
            self.assertGreaterEqual(p["observables_total"], 1)
        mem = knowledge._build_pack(seeds, "memory-and-inference-compute", as_of=date(2026, 11, 24))
        assert mem is not None
        self.assertGreaterEqual(len(mem["evidence_events"]), 1)
        for ev in mem["evidence_events"]:
            self.assertTrue(ev["source_uri"].startswith("http"))
            self.assertTrue(ev["known_time"].strip())

    def test_live_actions_non_empty_and_bucketed(self) -> None:
        seeds = knowledge._load_seeds()
        acts = knowledge._build_actions(seeds, limit=8)
        self.assertEqual(len(acts), 8)
        for a in acts:
            self.assertIn(a["bucket"], ("zero_token_check", "awaiting_primary_disclosure", "upstream_gap", "human_judgment"))
            self.assertTrue(a["target"].strip())
            self.assertTrue(a["action"].strip())

    def test_as_of_filters_future_and_replays_before_correction(self) -> None:
        events = [
            {
                "event_id": "ev1", "known_time": "2026-11-10T00:00:00Z",
                "corrects_event_id": "", "cancels_event_id": "",
            },
            {
                "event_id": "ev1-corr", "known_time": "2026-11-20T00:00:00Z",
                "corrects_event_id": "ev1", "cancels_event_id": "",
            },
            {
                "event_id": "ev2-future", "known_time": "2026-12-01T00:00:00Z",
                "corrects_event_id": "", "cancels_event_id": "",
            },
        ]
        active_early, excl_early, sup_early = knowledge._filter_evidence_as_of(events, date(2026, 11, 15))
        self.assertEqual([e["event_id"] for e in active_early], ["ev1"])
        self.assertEqual(excl_early, 2)
        self.assertEqual(sup_early, 0)

        active_late, excl_late, sup_late = knowledge._filter_evidence_as_of(events, date(2026, 11, 25))
        self.assertEqual([e["event_id"] for e in active_late], ["ev1-corr"])
        self.assertEqual(excl_late, 1)
        self.assertEqual(sup_late, 1)

    def test_negative_missing_required_col_exit_1(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _write_csv(d / "themes.csv", ["theme_id", "name"], [{"theme_id": "t1", "name": "Missing cols"}])
            code, report = knowledge._evaluate_theme_dir(d)
            self.assertEqual(code, 1)
            self.assertEqual(report["status"], "invalid")

    def test_negative_missing_dir_exit_2(self) -> None:
        code, report = knowledge._evaluate_theme_dir(Path("/nonexistent/path/xyz123"))
        self.assertEqual(code, 2)
        self.assertEqual(report["status"], "error")

    def test_positive_complete_theme_promotes_real_schema(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _write_csv(d / "themes.csv", knowledge.REQUIRED_SCHEMAS["themes"], [{
                "theme_id": "synth-pos", "name": "Synthetic Positive", "rank": "1",
                "status": "本命", "big_shift": "Shift", "decision_cutoff": "2026-11-24",
                "next_review_trigger": "Next 10-K",
            }])
            _write_csv(d / "theme_falsifiers.csv", knowledge.REQUIRED_SCHEMAS["theme_falsifiers"], [{
                "falsifier_id": "f1", "theme_id": "synth-pos", "falsifier": "Margin drops",
                "linked_observable_id": "o1", "falsifier_status": "open", "evidence_status": "fact",
            }])
            _write_csv(d / "theme_distribution.csv", knowledge.REQUIRED_SCHEMAS["theme_distribution"], [{
                "distribution_id": "d1", "theme_id": "synth-pos", "scarce_function": "Func",
                "payer_and_paid_outcome": "Metric", "free_distributor": "None",
                "free_distribution_route": "None", "remaining_moat": "Installed fleet",
                "evidence_status": "fact", "next_primary_source": "https://example.com/10-K",
            }])
            _write_csv(d / "theme_observables.csv", knowledge.REQUIRED_SCHEMAS["theme_observables"], [{
                "observable_id": "o1", "theme_id": "synth-pos", "label": "O1",
                "observable": "Margin > 20%", "confirm_condition": "10-K",
                "falsify_condition": "< 20%", "evidence_status": "confirmed",
                "next_primary_source": "https://example.com/10-K", "next_check": "Q1",
            }])
            code, report = knowledge._evaluate_theme_dir(d)
            self.assertEqual(code, 0)
            self.assertEqual(report["promoted"], ["synth-pos"])

    def test_transfer_zero_code_change_real_schema(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            d = Path(td)
            _write_csv(d / "themes.csv", knowledge.REQUIRED_SCHEMAS["themes"], [{
                "theme_id": "space-laser-relay", "name": "Space Laser Relay", "rank": "7",
                "status": "探索", "big_shift": "Optical ISL", "decision_cutoff": "2026-11-24",
                "next_review_trigger": "FCC filing",
            }])
            _write_csv(d / "theme_falsifiers.csv", knowledge.REQUIRED_SCHEMAS["theme_falsifiers"], [{
                "falsifier_id": "f1", "theme_id": "space-laser-relay", "falsifier": "Launch cost > 2x",
                "linked_observable_id": "o1", "falsifier_status": "open", "evidence_status": "inference",
            }])
            code, report = knowledge._evaluate_theme_dir(d)
            self.assertEqual(code, 0)
            self.assertEqual(report["themes"], ["space-laser-relay"])


if __name__ == "__main__":
    unittest.main()
