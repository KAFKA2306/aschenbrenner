#!/usr/bin/env python3
"""Append-only decision history stored as JSON Lines."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any


def _read_records(store: Path) -> list[dict[str, Any]]:
    if not store.exists():
        return []
    records: list[dict[str, Any]] = []
    try:
        with store.open("r", encoding="utf-8") as handle:
            for line_number, line in enumerate(handle, start=1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as exc:
                    raise ValueError(f"invalid JSON on line {line_number}: {exc.msg}") from exc
                if not isinstance(record, dict):
                    raise ValueError(f"line {line_number} must contain a JSON object")
                records.append(record)
    except OSError as exc:
        raise ValueError(f"cannot read store {store}: {exc}") from exc
    return records


def _valid_date(value: str, field: str) -> str:
    try:
        parsed = date.fromisoformat(value)
    except ValueError as exc:
        raise ValueError(f"{field} must be a valid YYYY-MM-DD date") from exc
    if parsed.isoformat() != value:
        raise ValueError(f"{field} must use YYYY-MM-DD format")
    return value


def _record(args: argparse.Namespace) -> int:
    fields = (
        "decision_id", "subject_id", "as_of", "prior_judgment", "new_judgment",
        "reason", "source_url", "source_hash", "next_observation",
    )
    for field in fields:
        value = getattr(args, field)
        if not value.strip():
            raise ValueError(f"{field.replace('_', '-')} must not be empty")
    _valid_date(args.as_of, "as-of")
    if args.version < 1:
        raise ValueError("version must be at least 1")

    records = _read_records(args.store)
    matching = [r for r in records if r.get("decision_id") == args.decision_id]
    if any(r.get("version") == args.version for r in matching):
        raise ValueError(f"version {args.version} already exists for decision {args.decision_id}")
    if args.supersedes_version is not None:
        if args.supersedes_version >= args.version:
            raise ValueError("supersedes-version must be less than version")
        if not any(r.get("version") == args.supersedes_version for r in matching):
            raise ValueError(
                f"supersedes-version {args.supersedes_version} is not registered "
                f"for decision {args.decision_id}"
            )

    record: dict[str, Any] = {
        "decision_id": args.decision_id,
        "subject_id": args.subject_id,
        "version": args.version,
        "as_of": args.as_of,
        "prior_judgment": args.prior_judgment,
        "new_judgment": args.new_judgment,
        "reason": args.reason,
        "source_url": args.source_url,
        "source_hash": args.source_hash,
        "next_observation": args.next_observation,
    }
    if args.supersedes_version is not None:
        record["supersedes_version"] = args.supersedes_version

    try:
        args.store.parent.mkdir(parents=True, exist_ok=True)
        with args.store.open("a", encoding="utf-8", newline="\n") as handle:
            handle.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
    except OSError as exc:
        raise ValueError(f"cannot append to store {args.store}: {exc}") from exc
    print(json.dumps(record, ensure_ascii=False, sort_keys=True, indent=2))
    return 0


def _replay(args: argparse.Namespace) -> int:
    records = [r for r in _read_records(args.store) if r.get("decision_id") == args.decision_id]
    if args.as_of:
        _valid_date(args.as_of, "as-of")
        records = [r for r in records if r.get("as_of", "") <= args.as_of]
    records.sort(key=lambda r: (r.get("version", 0), r.get("as_of", "")))
    print(json.dumps({"decision_id": args.decision_id, "versions": records},
                     sort_keys=True, ensure_ascii=False, indent=2))
    return 0


def _affected(args: argparse.Namespace) -> int:
    records = _read_records(args.store)
    result = []
    for record in records:
        if record.get("source_hash") != args.source_hash:
            continue
        later = sorted(
            r.get("version") for r in records
            if r.get("decision_id") == record.get("decision_id")
            and isinstance(r.get("version"), int)
            and isinstance(record.get("version"), int)
            and r["version"] > record["version"]
        )
        result.append({
            "record": record,
            "has_later_version": bool(later),
            "later_versions": later,
        })
    print(json.dumps(result, sort_keys=True, ensure_ascii=False, indent=2))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)

    record = subparsers.add_parser("record-decision", help="append one decision version")
    record.add_argument("--store", type=Path, required=True)
    record.add_argument("--decision-id", required=True)
    record.add_argument("--subject-id", required=True)
    record.add_argument("--version", type=int, required=True)
    record.add_argument("--as-of", required=True)
    record.add_argument("--prior-judgment", required=True)
    record.add_argument("--new-judgment", required=True)
    record.add_argument("--reason", required=True)
    record.add_argument("--source-url", required=True)
    record.add_argument("--source-hash", required=True)
    record.add_argument("--supersedes-version", type=int)
    record.add_argument("--next-observation", required=True)
    record.set_defaults(handler=_record)

    replay = subparsers.add_parser("replay-decision", help="replay a decision version chain")
    replay.add_argument("--store", type=Path, required=True)
    replay.add_argument("--decision-id", required=True)
    replay.add_argument("--as-of")
    replay.set_defaults(handler=_replay)

    affected = subparsers.add_parser("affected-by-revision", help="find records using a source hash")
    affected.add_argument("--store", type=Path, required=True)
    affected.add_argument("--source-hash", required=True)
    affected.set_defaults(handler=_affected)
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.handler(args)
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
