#!/usr/bin/env python3
"""Offline tests for the deterministic upstream gap issue tool."""

from __future__ import annotations

import contextlib
import io
import json
import subprocess
import sys
import unittest
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import upstream_issues as tool


class FakeGh:
    def __init__(self, issues=None):
        self.issues = {repo: list(rows) for repo, rows in (issues or {}).items()}
        self.calls: list[list[str]] = []
        self.creates = 0
        self.edits = 0

    def _repo(self, args):
        return args[args.index("--repo") + 1]

    def __call__(self, args, input_text=None):
        self.calls.append(list(args))
        if args[:3] == ["gh", "issue", "list"]:
            repo = self._repo(args)
            payload = json.dumps(self.issues.get(repo, []), ensure_ascii=False)
            return subprocess.CompletedProcess(args, 0, payload, "")
        if args[:3] == ["gh", "issue", "create"]:
            repo = self._repo(args)
            title = args[args.index("--title") + 1]
            body_path = Path(args[args.index("--body-file") + 1])
            assert body_path.exists(), "temporary body file must exist during gh call"
            body = body_path.read_text(encoding="utf-8")
            self.creates += 1
            number = 100 + self.creates
            url = f"https://github.com/{repo}/issues/{number}"
            self.issues.setdefault(repo, []).append({
                "number": number, "title": title, "body": body,
                "state": "OPEN", "url": url,
            })
            return subprocess.CompletedProcess(args, 0, url + "\n", "")
        if args[:3] == ["gh", "issue", "edit"]:
            repo = self._repo(args)
            number = int(args[args.index("--repo") + 2])
            body_path = Path(args[args.index("--body-file") + 1])
            body = body_path.read_text(encoding="utf-8")
            self.edits += 1
            for issue in self.issues.setdefault(repo, []):
                if issue["number"] == number:
                    issue["body"] = body
            return subprocess.CompletedProcess(args, 0, "", "")
        raise AssertionError(f"unexpected gh command: {args}")


def run_main(argv, runner):
    out = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        code = tool.main(argv, runner=runner)
    return code, out.getvalue(), err.getvalue()


class RegistryTests(unittest.TestCase):
    def test_real_registry_covers_multiple_themes_with_primary_flagship(self):
        gaps = tool.load_gaps()
        self.assertEqual(
            set(gaps),
            {
                "robot-physical-ai-observations",
                "robot-component-capacity-tooling",
                "robot-joint-part-number-qualified-capacity",
                "frontier-lab-model-generation-economics",
                "memory-product-invested-cash",
                "power-equipment-contract-economics",
                "ai-asset-life-impairment",
            },
        )
        for gap in gaps.values():
            self.assertTrue(gap["acceptance_criteria"])
            self.assertTrue(gap["evidence_url"].startswith("https://"))
        theme_ids = {gap["theme_id"] for gap in gaps.values()}
        self.assertGreaterEqual(len(theme_ids), 5)
        self.assertIn("robot-intelligence", theme_ids)

    @staticmethod
    def memory_row():
        return dict(next(
            row for row in tool._read_csv(tool.GAPS)
            if row["gap_id"] == "memory-product-invested-cash"
        ))

    def test_invalid_reference_is_rejected(self):
        broken = self.memory_row()
        broken["observable_id"] = "does-not-exist"
        with self.assertRaisesRegex(tool.GapValidationError, "unknown observable_id"):
            tool.validate_gaps(
                [broken], {"memory-and-inference-compute"},
                {"mem-o3-post-investment-cash": "memory-and-inference-compute"},
            )

    def test_theme_mismatch_is_rejected(self):
        broken = self.memory_row()
        broken["theme_id"] = "robot-intelligence"
        with self.assertRaisesRegex(tool.GapValidationError, "belongs to"):
            tool.validate_gaps(
                [broken], {"memory-and-inference-compute", "robot-intelligence"},
                {"mem-o3-post-investment-cash": "memory-and-inference-compute"},
            )

    def test_missing_field_is_rejected(self):
        broken = self.memory_row()
        broken["why_needed"] = ""
        with self.assertRaisesRegex(tool.GapValidationError, "why_needed is empty"):
            tool.validate_gaps(
                [broken], {"memory-and-inference-compute"},
                {"mem-o3-post-investment-cash": "memory-and-inference-compute"},
            )

    def test_duplicate_gap_id_is_rejected(self):
        row = self.memory_row()
        with self.assertRaisesRegex(tool.GapValidationError, "duplicate gap_id"):
            tool.validate_gaps(
                [row, row], {"memory-and-inference-compute"},
                {"mem-o3-post-investment-cash": "memory-and-inference-compute"},
            )

    def test_unknown_gap_selection_fails(self):
        with self.assertRaisesRegex(tool.GapValidationError, "unknown gap_id"):
            tool.select_gaps(tool.load_gaps(), ["missing-gap"])


class RenderTests(unittest.TestCase):
    def test_render_contains_marker_sections_and_checkboxes(self):
        template = tool.TEMPLATE.read_text(encoding="utf-8")
        gaps = tool.load_gaps()
        for gap in gaps.values():
            body = tool.render_issue(template, gap)
            self.assertTrue(body.startswith(tool.marker(gap["gap_id"]) + "\n"))
            self.assertNotIn("{{", body)
            self.assertNotIn("}}", body)
            for section in tool.REQUIRED_SECTIONS:
                self.assertIn(section, body)
            self.assertGreaterEqual(body.count("- [ ] "), 3)
            self.assertIn(gap["missing_observation"], body)
            self.assertIn(gap["observed_at"], body)
            self.assertIn(gap["evidence_url"], body)

    def test_empty_related_issues_renders_none(self):
        template = tool.TEMPLATE.read_text(encoding="utf-8")
        gap = dict(tool.load_gaps()["memory-product-invested-cash"])
        gap["related_issues"] = ""
        body = tool.render_issue(template, gap)
        self.assertIn("- 関連する既存Issue: なし", body)

    def test_template_unknown_placeholder_fails(self):
        gap = tool.load_gaps()["memory-product-invested-cash"]
        broken = tool.TEMPLATE.read_text(encoding="utf-8") + "\n{{unknown}}\n"
        with self.assertRaisesRegex(tool.GapValidationError, "unknown placeholders"):
            tool.render_issue(broken, gap)


class DryRunTests(unittest.TestCase):
    def test_dry_run_never_calls_gh(self):
        def exploding_runner(args):
            raise AssertionError("dry-run must not call gh")

        code, out, err = run_main(["--json"], exploding_runner)
        self.assertEqual(code, 0, err)
        payload = json.loads(out)
        self.assertEqual(payload["mode"], "dry-run")
        gaps = tool.load_gaps()
        self.assertEqual(len(payload["gaps"]), len(gaps))
        self.assertTrue(all(g["body_chars"] > 200 for g in payload["gaps"]))
        ranks = [g["theme_rank"] for g in payload["gaps"]]
        self.assertEqual(ranks, sorted(ranks))
        self.assertTrue(all(rank is not None for rank in ranks))

    def test_single_gap_dry_run_prints_rendered_body(self):
        code, out, err = run_main(
            ["--gap", "memory-product-invested-cash"],
            lambda args: (_ for _ in ()).throw(AssertionError("gh called")),
        )
        self.assertEqual(code, 0, err)
        self.assertTrue(out.startswith(tool.marker("memory-product-invested-cash")))
        self.assertIn("## 完了条件", out)

    def test_bad_gap_returns_nonzero(self):
        code, out, err = run_main(["--gap", "nope"], tool.run_command)
        self.assertEqual(code, 2)
        self.assertIn("unknown gap_id", err)


class ApplyTests(unittest.TestCase):
    def test_apply_creates_once_then_skips_and_keeps_body_utf8(self):
        fake = FakeGh()
        code, out, err = run_main(["--apply", "--json"], fake)
        self.assertEqual(code, 0, err)
        first = json.loads(out)["gaps"]
        count = len(tool.load_gaps())
        self.assertEqual([row["action"] for row in first], ["created"] * count)
        self.assertEqual(fake.creates, count)
        for call in fake.calls:
            if call[:3] == ["gh", "issue", "create"]:
                self.assertIn("--body-file", call)
                self.assertFalse(any("missing_observation" in part for part in call))
        code, out, err = run_main(["--apply", "--json"], fake)
        self.assertEqual(code, 0, err)
        second = json.loads(out)["gaps"]
        self.assertEqual([row["action"] for row in second], ["skipped_existing"] * count)
        self.assertEqual(fake.creates, count)
        body = fake.issues["KAFKA2306/semiconductor-earnings-model"][0]["body"]
        self.assertIn("## 欠けている観測", body)
        self.assertIn("ロボット", body)

    def test_closed_existing_issue_is_skipped_not_reopened(self):
        gap = tool.load_gaps()["memory-product-invested-cash"]
        fake = FakeGh({
            gap["upstream_repo"]: [{
                "number": 7,
                "title": gap["title"],
                "body": tool.marker(gap["gap_id"]) + "\nold",
                "state": "CLOSED",
                "url": "https://github.com/KAFKA2306/semiconductor-earnings-model/issues/7",
            }]
        })
        code, out, err = run_main(
            ["--apply", "--json", "--gap", gap["gap_id"]], fake
        )
        self.assertEqual(code, 0, err)
        row = json.loads(out)["gaps"][0]
        self.assertEqual(row["action"], "skipped_existing")
        self.assertEqual(row["state"], "CLOSED")
        self.assertEqual(fake.creates, 0)
        self.assertEqual(fake.edits, 0)

    def test_sync_existing_updates_only_open_issue_when_requested(self):
        gap = tool.load_gaps()["memory-product-invested-cash"]
        template = tool.TEMPLATE.read_text(encoding="utf-8")
        expected = tool.render_issue(template, gap)
        open_issue = {
            "number": 8, "title": gap["title"],
            "body": tool.marker(gap["gap_id"]) + "\nold body",
            "state": "OPEN",
            "url": "https://github.com/KAFKA2306/semiconductor-earnings-model/issues/8",
        }
        fake = FakeGh({gap["upstream_repo"]: [open_issue]})
        code, out, err = run_main(
            ["--apply", "--json", "--sync-existing", "--gap", gap["gap_id"]], fake
        )
        self.assertEqual(code, 0, err)
        row = json.loads(out)["gaps"][0]
        self.assertEqual(row["action"], "updated_existing")
        self.assertEqual(fake.edits, 1)
        self.assertEqual(open_issue["body"], expected)
        code, out, err = run_main(
            ["--apply", "--json", "--sync-existing", "--gap", gap["gap_id"]], fake
        )
        self.assertEqual(json.loads(out)["gaps"][0]["action"], "skipped_existing")
        self.assertEqual(fake.edits, 1)

    def test_gh_failure_returns_nonzero(self):
        def failing_runner(args):
            return subprocess.CompletedProcess(args, 1, "", "network down")

        code, out, err = run_main(["--apply"], failing_runner)
        self.assertEqual(code, 2)
        self.assertIn("network down", err)


if __name__ == "__main__":
    unittest.main(verbosity=2)
