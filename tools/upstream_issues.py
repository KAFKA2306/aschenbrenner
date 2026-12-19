#!/usr/bin/env python3
"""Render and optionally file structured upstream data-gap issues deterministically.

The registry is seeds/upstream_data_gaps.csv and the issue body template is
templates/upstream-data-gap.md. Dry-run is the default and never calls gh or
the network. --apply creates one issue per gap only when no existing issue
(open or closed) carries the gap's hidden marker.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GAPS = ROOT / "seeds/upstream_data_gaps.csv"
TEMPLATE = ROOT / "templates/upstream-data-gap.md"
THEMES = ROOT / "seeds/themes.csv"
OBSERVABLES = ROOT / "seeds/theme_observables.csv"

FIELDS = (
    "gap_id",
    "upstream_repo",
    "theme_id",
    "observable_id",
    "title",
    "missing_observation",
    "why_needed",
    "current_observation",
    "requested_output",
    "acceptance_criteria",
    "evidence_url",
    "related_issues",
    "observed_at",
)
OPTIONAL_FIELDS = ("related_issues",)
REQUIRED_SECTIONS = (
    "## 依頼元",
    "## 欠けている観測",
    "## なぜ要るか（判定を動かす条件）",
    "## いま観測できていること・欠測の確認",
    "## 期待する上流の出力",
    "## 完了条件",
    "## 境界",
    "## 関連",
)
GAP_ID_PATTERN = re.compile(r"[a-z0-9][a-z0-9-]*")
REPO_PATTERN = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
ISSUE_URL_PATTERN = re.compile(r"https://github\.com/\S+/issues/\d+")


class GapValidationError(ValueError):
    """Raised when the gap registry or template violates its contract."""


def marker(gap_id: str) -> str:
    return f"<!-- aschenbrenner-upstream-gap: {gap_id} -->"


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        if reader.fieldnames != list(FIELDS):
            raise GapValidationError(
                f"{path.name}: columns must be {','.join(FIELDS)}"
            )
        return list(reader)


def _https_url(value: str) -> bool:
    parsed = urlsplit(value)
    return parsed.scheme == "https" and bool(parsed.hostname)


def validate_gaps(
    rows: list[dict[str, str | None]],
    theme_ids: set[str],
    observable_themes: dict[str, str],
) -> dict[str, dict[str, str]]:
    gaps: dict[str, dict[str, str]] = {}
    for line_number, raw in enumerate(rows, 2):
        if set(raw) != set(FIELDS):
            raise GapValidationError(f"line {line_number}: unexpected columns")
        row = {field: (raw.get(field) or "") for field in FIELDS}
        for field in FIELDS:
            value = row[field]
            if value != value.strip():
                raise GapValidationError(
                    f"line {line_number}: {field} has surrounding whitespace"
                )
            if field not in OPTIONAL_FIELDS and not value:
                raise GapValidationError(f"line {line_number}: {field} is empty")
        gap_id = row["gap_id"]
        prefix = f"{gap_id or line_number}"
        if not GAP_ID_PATTERN.fullmatch(gap_id):
            raise GapValidationError(f"{prefix}: invalid gap_id")
        if gap_id in gaps:
            raise GapValidationError(f"{prefix}: duplicate gap_id")
        if not REPO_PATTERN.fullmatch(row["upstream_repo"]):
            raise GapValidationError(f"{prefix}: invalid upstream_repo")
        if row["theme_id"] not in theme_ids:
            raise GapValidationError(f"{prefix}: unknown theme_id {row['theme_id']}")
        if row["observable_id"] not in observable_themes:
            raise GapValidationError(
                f"{prefix}: unknown observable_id {row['observable_id']}"
            )
        if observable_themes[row["observable_id"]] != row["theme_id"]:
            raise GapValidationError(
                f"{prefix}: observable {row['observable_id']} belongs to "
                f"{observable_themes[row['observable_id']]}, not {row['theme_id']}"
            )
        if "\n" in row["title"] or marker(gap_id) in row["title"]:
            raise GapValidationError(f"{prefix}: title must be one plain line")
        try:
            date.fromisoformat(row["observed_at"])
        except ValueError as error:
            raise GapValidationError(
                f"{prefix}: observed_at must be YYYY-MM-DD"
            ) from error
        if not _https_url(row["evidence_url"]):
            raise GapValidationError(f"{prefix}: evidence_url must be https://")
        for url in row["related_issues"].splitlines():
            if url and not _https_url(url):
                raise GapValidationError(
                    f"{prefix}: related_issues must contain https:// URLs"
                )
        if not parse_acceptance(row["acceptance_criteria"]):
            raise GapValidationError(f"{prefix}: acceptance_criteria is empty")
        gaps[gap_id] = row
    if not gaps:
        raise GapValidationError("upstream_data_gaps.csv has no rows")
    return gaps


def load_theme_meta(path: Path = THEMES) -> dict[str, dict[str, object]]:
    with path.open(encoding="utf-8", newline="") as source:
        return {
            row["theme_id"]: {
                "rank": int(row["rank"]),
                "status": row["status"],
                "name": row["name"],
            }
            for row in csv.DictReader(source)
        }


def load_gaps(
    path: Path = GAPS,
    themes_path: Path = THEMES,
    observables_path: Path = OBSERVABLES,
) -> dict[str, dict[str, str]]:
    with themes_path.open(encoding="utf-8", newline="") as source:
        theme_ids = {row["theme_id"] for row in csv.DictReader(source)}
    with observables_path.open(encoding="utf-8", newline="") as source:
        observable_themes = {
            row["observable_id"]: row["theme_id"] for row in csv.DictReader(source)
        }
    return validate_gaps(_read_csv(path), theme_ids, observable_themes)


def parse_acceptance(value: str) -> list[str]:
    items = []
    for line in value.splitlines():
        line = line.strip()
        line = re.sub(r"^- \[ \]\s*", "", line)
        if line:
            items.append(line)
    return items


def render_issue(template: str, gap: dict[str, str]) -> str:
    checklist = "\n".join(f"- [ ] {item}" for item in parse_acceptance(
        gap["acceptance_criteria"]
    ))
    related = gap["related_issues"].strip()
    related_section = (
        "\n".join(f"- 関連する既存Issue: {url}" for url in related.splitlines())
        if related
        else "- 関連する既存Issue: なし"
    )
    values = {
        **gap,
        "acceptance_checklist": checklist,
        "related_section": related_section,
    }
    body = template.replace("\r\n", "\n")
    for key, value in values.items():
        body = body.replace("{{" + key + "}}", value)
    leftover = sorted(set(re.findall(r"\{\{([^{}]+)\}\}", body)))
    if leftover:
        raise GapValidationError(
            "template has unknown placeholders: " + ", ".join(leftover)
        )
    body = body.rstrip() + "\n"
    if not body.startswith(marker(gap["gap_id"]) + "\n"):
        raise GapValidationError("rendered body must start with the gap marker")
    for section in REQUIRED_SECTIONS:
        if section not in body:
            raise GapValidationError(f"rendered body is missing section: {section}")
    return body


def select_gaps(
    gaps: dict[str, dict[str, str]],
    requested: list[str] | None,
    theme_meta: dict[str, dict[str, object]] | None = None,
) -> list[dict[str, str]]:
    if requested:
        unknown = [gap_id for gap_id in requested if gap_id not in gaps]
        if unknown:
            raise GapValidationError("unknown gap_id: " + ", ".join(unknown))
        return [gaps[gap_id] for gap_id in requested]
    items = list(gaps.values())
    if theme_meta:
        items.sort(key=lambda gap: (
            int(theme_meta[gap["theme_id"]]["rank"]),
            gap["gap_id"],
        ))
    return items


def theme_fields(
    gap: dict[str, str], theme_meta: dict[str, dict[str, object]] | None
) -> dict[str, object]:
    meta = (theme_meta or {}).get(gap["theme_id"], {})
    return {
        "theme_id": gap["theme_id"],
        "theme_rank": meta.get("rank"),
        "theme_status": meta.get("status"),
        "theme_name": meta.get("name"),
    }


def find_existing_issue(
    issues: list[dict[str, object]], gap_id: str
) -> dict[str, object] | None:
    wanted = marker(gap_id)
    for issue in issues:
        if wanted in str(issue.get("body") or ""):
            return issue
    return None


def run_command(args: list[str], input_text: str | None = None):
    return subprocess.run(
        args,
        input=input_text,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def _checked(runner, args: list[str], action: str):
    result = runner(args)
    if result.returncode != 0:
        raise RuntimeError(
            f"gh {action} failed ({result.returncode}): "
            f"{(result.stderr or result.stdout).strip()}"
        )
    return result


def _list_issues(repo: str, runner) -> list[dict[str, object]]:
    result = _checked(
        runner,
        [
            "gh",
            "issue",
            "list",
            "--repo",
            repo,
            "--state",
            "all",
            "--limit",
            "1000",
            "--json",
            "number,title,body,state,url",
        ],
        "issue list",
    )
    try:
        issues = json.loads(result.stdout or "[]")
    except json.JSONDecodeError as error:
        raise RuntimeError(f"gh issue list returned invalid JSON: {error}") from error
    if not isinstance(issues, list):
        raise RuntimeError("gh issue list did not return a JSON array")
    return issues


def _write_temp_body(body: str) -> str:
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        newline="\n",
        suffix=".md",
        prefix="aschenbrenner-gap-",
        delete=False,
    ) as handle:
        handle.write(body)
        return handle.name


def _create_issue(repo: str, title: str, body: str, runner) -> str:
    path = _write_temp_body(body)
    try:
        result = _checked(
            runner,
            [
                "gh",
                "issue",
                "create",
                "--repo",
                repo,
                "--title",
                title,
                "--body-file",
                path,
            ],
            "issue create",
        )
    finally:
        Path(path).unlink(missing_ok=True)
    lines = [line.strip() for line in (result.stdout or "").splitlines() if line.strip()]
    url = lines[-1] if lines else ""
    match = ISSUE_URL_PATTERN.search(url)
    if not match:
        raise RuntimeError(f"could not read created issue URL from gh output: {url!r}")
    return match.group(0)


def _edit_issue(repo: str, number: object, body: str, runner) -> None:
    path = _write_temp_body(body)
    try:
        _checked(
            runner,
            [
                "gh",
                "issue",
                "edit",
                "--repo",
                repo,
                str(number),
                "--body-file",
                path,
            ],
            "issue edit",
        )
    finally:
        Path(path).unlink(missing_ok=True)


def apply_gaps(
    items: list[tuple[dict[str, str], str]],
    runner=run_command,
    sync_existing: bool = False,
    theme_meta: dict[str, dict[str, object]] | None = None,
) -> list[dict[str, object]]:
    issues_by_repo: dict[str, list[dict[str, object]]] = {}
    results: list[dict[str, object]] = []
    for gap, body in items:
        repo = gap["upstream_repo"]
        if repo not in issues_by_repo:
            issues_by_repo[repo] = _list_issues(repo, runner)
        existing = find_existing_issue(issues_by_repo[repo], gap["gap_id"])
        if existing is not None:
            state = str(existing.get("state") or "")
            action = "skipped_existing"
            synced = False
            if (
                sync_existing
                and state.lower() == "open"
                and str(existing.get("body") or "").replace("\r\n", "\n").rstrip()
                != body.rstrip()
            ):
                _edit_issue(repo, existing.get("number"), body, runner)
                existing["body"] = body
                action = "updated_existing"
                synced = True
            results.append({
                "gap_id": gap["gap_id"],
                **theme_fields(gap, theme_meta),
                "upstream_repo": repo,
                "title": gap["title"],
                "action": action,
                "state": state,
                "number": existing.get("number"),
                "issue_url": existing.get("url"),
                "synced": synced,
            })
            continue
        url = _create_issue(repo, gap["title"], body, runner)
        number_match = re.search(r"/issues/(\d+)$", url)
        number = int(number_match.group(1)) if number_match else None
        issues_by_repo[repo].append({
            "number": number,
            "title": gap["title"],
            "body": body,
            "state": "OPEN",
            "url": url,
        })
        results.append({
            "gap_id": gap["gap_id"],
            **theme_fields(gap, theme_meta),
            "upstream_repo": repo,
            "title": gap["title"],
            "action": "created",
            "state": "OPEN",
            "number": number,
            "issue_url": url,
            "synced": False,
        })
    return results


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true",
                        help="Create missing upstream issues with gh (default: dry-run)")
    parser.add_argument("--gap", action="append", metavar="GAP_ID",
                        help="Limit to one gap_id (repeatable)")
    parser.add_argument("--sync-existing", action="store_true",
                        help="With --apply, update an existing open issue body if it differs")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON")
    return parser


def main(argv: list[str] | None = None, runner=run_command) -> int:
    args = build_parser().parse_args(argv)
    try:
        gaps = load_gaps()
        theme_meta = load_theme_meta()
        selected = select_gaps(gaps, args.gap, theme_meta)
        template = TEMPLATE.read_text(encoding="utf-8")
        items = [(gap, render_issue(template, gap)) for gap in selected]
        if args.apply:
            results = apply_gaps(items, runner=runner,
                                 sync_existing=args.sync_existing,
                                 theme_meta=theme_meta)
            payload = {"mode": "apply", "gaps": results}
            if args.json:
                print(json.dumps(payload, ensure_ascii=False, indent=2))
            else:
                for row in results:
                    state = f" ({row['state']})" if row["state"] else ""
                    print(f"#{row['theme_rank']} {row['gap_id']}: {row['action']}{state} {row['issue_url']}")
            return 0
        payload = {
            "mode": "dry-run",
            "gaps": [{
                "gap_id": gap["gap_id"],
                **theme_fields(gap, theme_meta),
                "upstream_repo": gap["upstream_repo"],
                "observable_id": gap["observable_id"],
                "title": gap["title"],
                "body_chars": len(body),
                "marker": marker(gap["gap_id"]),
                "body": body,
            } for gap, body in items],
        }
        if args.json:
            print(json.dumps(payload, ensure_ascii=False, indent=2))
        elif args.gap and len(items) == 1:
            print(items[0][1], end="")
        else:
            print(f"dry-run: {len(items)} gap(s); gh not called; ordered by themes.csv rank")
            for gap, body in items:
                meta = theme_fields(gap, theme_meta)
                print(
                    f"#{meta['theme_rank']} {gap['theme_id']} [{meta['theme_status']}]"
                    f"\t{gap['gap_id']}\t{len(body)} chars\t{gap['title']}"
                )
            print("Preview one body: --gap <gap_id> or --json; create missing issues: --apply")
        return 0
    except (GapValidationError, RuntimeError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
