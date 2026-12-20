#!/usr/bin/env python3
"""Deterministic, zero-token context & validation engine for aschenbrenner.

Subcommands:
  map     [--max-chars N] [--format text|json]
  pack    <id|query> [--as-of YYYY-MM-DD] [--max-chars N] [--format text|json]
  actions [--limit N] [--format text|json]
  validate-theme <path> [--format text|json]

Exit codes (aligned with Kafstyler transfer-kit contract):
  0 = ok / valid
  1 = contract / validation failure
  2 = usage / missing target error
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SEEDS_DIR = ROOT / "seeds"

VALID_THEME_STATES = {"exploring", "active", "hold", "validated", "retired", "needs_evidence"}
VALID_STACK_ROLES = {"beneficiary", "payer", "substitute", "commoditized", "enabler", "bottleneck", "neutral"}
REQUIRED_THEME_COLS = ("theme_id", "rank", "title")


def _read_csv(path: Path) -> list[dict[str, str]]:
    if not path.is_file():
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _load_seeds(seeds_dir: Path = SEEDS_DIR) -> dict[str, list[dict[str, str]]]:
    names = [
        "themes",
        "theme_distribution",
        "theme_stack_roles",
        "theme_observables",
        "theme_falsifiers",
        "theme_bet_links",
        "theme_knowledge_links",
        "asi_bet",
        "asi_bet_claims",
        "asi_bet_falsifiers",
        "constraint_nodes",
        "causal_hypotheses",
        "defeaters",
        "evidence_events",
        "review_lifecycles",
        "upstream_data_gaps",
    ]
    return {n: _read_csv(seeds_dir / f"{n}.csv") for n in names}


def _parse_iso_date(val: str | None) -> date | None:
    if not val:
        return None
    s = val.strip()[:10]
    try:
        return date.fromisoformat(s)
    except ValueError:
        return None


def _pick(row: dict[str, str], *keys: str) -> str:
    for k in keys:
        v = (row.get(k) or "").strip()
        if v:
            return v
    return ""


def _trim_payload(text: str, max_chars: int, refetch_cmd: str, omitted_note: str) -> tuple[str, bool]:
    if len(text) <= max_chars:
        return text, False
    footer = f"\n... [truncated to {max_chars} chars; {omitted_note}; refetch: {refetch_cmd}]"
    budget = max(0, max_chars - len(footer))
    return text[:budget].rstrip() + footer, True


def _build_map(seeds: dict[str, list[dict[str, str]]]) -> dict[str, Any]:
    themes = sorted(seeds["themes"], key=lambda r: int(_pick(r, "rank") or 999))
    claims = seeds["asi_bet_claims"]
    falsifiers = seeds["theme_falsifiers"]
    gaps = seeds["upstream_data_gaps"]
    nodes = seeds["constraint_nodes"]
    lifecycles = seeds["review_lifecycles"]
    hold_count = sum(1 for r in themes if _pick(r, "status", "state").lower() in ("hold", "needs_evidence"))
    hold_count += sum(1 for r in claims if _pick(r, "evidence_status", "status").lower() in ("hold", "needs_evidence", "unverified"))

    theme_rows = [
        {
            "rank": int(_pick(t, "rank") or 0),
            "theme_id": _pick(t, "theme_id"),
            "title": _pick(t, "title", "theme_name"),
            "status": _pick(t, "status", "state") or "unspecified",
            "evidence_status": _pick(t, "evidence_status") or "unverified",
        }
        for t in themes
    ]
    next_actions = _build_actions(seeds, limit=1)
    return {
        "counts": {
            "themes": len(themes),
            "asi_bet_claims": len(claims),
            "constraint_nodes": len(nodes),
            "theme_falsifiers": len(falsifiers),
            "upstream_data_gaps": len(gaps),
            "review_lifecycles": len(lifecycles),
            "hold_or_unverified": hold_count,
        },
        "themes": theme_rows,
        "top_next_action": next_actions[0] if next_actions else None,
    }


def _format_map_text(data: dict[str, Any]) -> str:
    c = data["counts"]
    lines = [
        "=== aschenbrenner 0-token map ===",
        (
            f"themes={c['themes']} claims={c['asi_bet_claims']} nodes={c['constraint_nodes']} "
            f"falsifiers={c['theme_falsifiers']} upstream_gaps={c['upstream_data_gaps']} "
            f"hold/unverified={c['hold_or_unverified']}"
        ),
        "Themes:",
    ]
    for t in data["themes"]:
        lines.append(f"  #{t['rank']} {t['theme_id']} [{t['status']}|{t['evidence_status']}] {t['title']}")
    top = data.get("top_next_action")
    if top:
        lines.append(f"Top action [{top['bucket']}]: {top['target']} -> {top['action']}")
    return "\n".join(lines)


def _match_theme(seeds: dict[str, list[dict[str, str]]], query: str) -> dict[str, str] | None:
    q = query.strip().lower()
    themes = seeds["themes"]
    for t in themes:
        if _pick(t, "theme_id").lower() == q:
            return t
    for t in themes:
        blob = " ".join(t.values()).lower()
        if q in blob:
            return t
    return None


def _build_pack(
    seeds: dict[str, list[dict[str, str]]],
    query: str,
    as_of: date | None = None,
) -> dict[str, Any] | None:
    theme = _match_theme(seeds, query)
    if theme is None:
        return None
    tid = _pick(theme, "theme_id")

    dist_rows = [r for r in seeds["theme_distribution"] if _pick(r, "theme_id") == tid]
    role_rows = [r for r in seeds["theme_stack_roles"] if _pick(r, "theme_id") == tid]
    obs_rows = [r for r in seeds["theme_observables"] if _pick(r, "theme_id") == tid]
    fals_rows = [r for r in seeds["theme_falsifiers"] if _pick(r, "theme_id") == tid]
    gap_rows = [r for r in seeds["upstream_data_gaps"] if _pick(r, "theme_id") == tid]
    bet_links = [r for r in seeds["theme_bet_links"] if _pick(r, "theme_id") == tid]

    # Strict as_of filtering on evidence_events (published_at <= as_of)
    included_events: list[dict[str, str]] = []
    excluded_future = 0
    for ev in seeds["evidence_events"]:
        ev_text = " ".join(ev.values()).lower()
        if tid.lower() not in ev_text and _pick(ev, "theme_id") not in ("", tid):
            continue
        pub = _parse_iso_date(_pick(ev, "published_at", "publication_date", "date"))
        if as_of is not None and pub is not None and pub > as_of:
            excluded_future += 1
            continue
        included_events.append(ev)

    # Also filter observables by published_at if present
    active_obs: list[dict[str, str]] = []
    for o in obs_rows:
        pub = _parse_iso_date(_pick(o, "published_at", "observed_at", "as_of_date"))
        if as_of is not None and pub is not None and pub > as_of:
            excluded_future += 1
            continue
        active_obs.append(
            {
                "observable_id": _pick(o, "observable_id"),
                "metric": _pick(o, "metric", "observable", "what_to_observe"),
                "status": _pick(o, "evidence_status", "status") or "unverified",
                "next_source": _pick(o, "next_primary_source", "source", "source_url"),
                "unit": _pick(o, "unit"),
                "published_at": _pick(o, "published_at", "observed_at", "as_of_date"),
            }
        )

    causal_branches = [
        {
            "role": _pick(r, "role", "stack_role"),
            "layer": _pick(r, "layer", "stack_layer"),
            "actor": _pick(r, "actor", "segment", "examples"),
            "mechanism": _pick(r, "mechanism", "value_shift", "notes")[:160],
        }
        for r in role_rows
    ]
    distribution = [
        {
            "unit_gate": _pick(r, "unit_gate", "missing_capability", "next_unit_capability"),
            "customer_metric": _pick(r, "customer_metric", "outcome_metric"),
            "free_distributor": _pick(r, "free_distributor", "who_gives_it_away"),
            "surviving_moat": _pick(r, "surviving_moat", "moat"),
            "evidence_status": _pick(r, "evidence_status") or "unverified",
        }
        for r in dist_rows
    ]
    falsifiers = [
        {
            "falsifier_id": _pick(r, "falsifier_id"),
            "condition": _pick(r, "condition", "falsifier", "trigger", "description")[:200],
            "status": _pick(r, "status", "state") or "active",
            "source": _pick(r, "source_url", "next_primary_source"),
        }
        for r in fals_rows
    ]
    gaps = [
        {
            "gap_id": _pick(r, "gap_id"),
            "missing": _pick(r, "missing_observation", "missing_metric", "summary")[:160],
            "why": _pick(r, "why_needed", "impact")[:120],
        }
        for r in gap_rows
    ]

    return {
        "target": {
            "theme_id": tid,
            "kind": "theme",
            "rank": int(_pick(theme, "rank") or 0),
            "title": _pick(theme, "title", "theme_name"),
            "status": _pick(theme, "status", "state") or "unspecified",
            "evidence_status": _pick(theme, "evidence_status") or "unverified",
            "as_of": as_of.isoformat() if as_of else None,
            "mechanism": _pick(theme, "core_change", "mechanism", "summary")[:240],
        },
        "distribution": distribution,
        "causal_branches": causal_branches,
        "evidence_events": [
            {
                "event_id": _pick(e, "event_id", "id"),
                "published_at": _pick(e, "published_at", "publication_date", "date"),
                "kind": _pick(e, "event_type", "kind") or "event",
                "unit": _pick(e, "unit"),
                "summary": _pick(e, "summary", "claim", "note")[:160],
                "source_url": _pick(e, "source_url", "url"),
            }
            for e in included_events
        ],
        "excluded_future_count": excluded_future,
        "falsifiers": falsifiers,
        "observables": active_obs,
        "upstream_gaps": gaps,
        "bet_links": [_pick(b, "claim_id") for b in bet_links if _pick(b, "claim_id")],
    }


def _format_pack_text(pack: dict[str, Any]) -> str:
    t = pack["target"]
    lines = [
        f"=== pack: {t['theme_id']} (#{t['rank']} {t['status']}|{t['evidence_status']}) ===",
        f"Title: {t['title']}",
    ]
    if t.get("as_of"):
        lines.append(f"as_of: {t['as_of']} (excluded_future={pack['excluded_future_count']})")
    if t.get("mechanism"):
        lines.append(f"Core: {t['mechanism']}")
    if pack["distribution"]:
        d = pack["distribution"][0]
        lines.append(
            f"Distribution: gate={d['unit_gate'] or 'NULL'} | metric={d['customer_metric'] or 'NULL'} | "
            f"free={d['free_distributor'] or 'NULL'} | moat={d['surviving_moat'] or 'NULL'}"
        )
    if pack["causal_branches"]:
        lines.append(f"Causal roles ({len(pack['causal_branches'])}):")
        for b in pack["causal_branches"][:6]:
            lines.append(f"  - [{b['role']}] {b['layer']}: {b['actor']} :: {b['mechanism']}")
    if pack["falsifiers"]:
        lines.append(f"Active falsifiers ({len(pack['falsifiers'])}):")
        for f in pack["falsifiers"][:5]:
            lines.append(f"  - {f['falsifier_id']} [{f['status']}]: {f['condition']}")
    if pack["observables"]:
        unconf = [o for o in pack["observables"] if o["status"].lower() in ("unverified", "missing", "needs_evidence", "pending")]
        lines.append(f"Observables: total={len(pack['observables'])}, unconfirmed={len(unconf)}")
        for o in unconf[:4]:
            lines.append(f"  - {o['observable_id']} [{o['status']}]: {o['metric']} (next: {o['next_source'] or 'NULL'})")
    if pack["upstream_gaps"]:
        lines.append(f"Upstream gaps ({len(pack['upstream_gaps'])}):")
        for g in pack["upstream_gaps"][:4]:
            lines.append(f"  - {g['gap_id']}: {g['missing']}")
    if pack["evidence_events"]:
        lines.append(f"Evidence events (<= as_of, {len(pack['evidence_events'])}):")
        for e in pack["evidence_events"][:4]:
            lines.append(f"  - {e['event_id']} ({e['published_at']} [{e['kind']}]): {e['summary']}")
    return "\n".join(lines)


def _build_actions(seeds: dict[str, list[dict[str, str]]], limit: int = 8) -> list[dict[str, Any]]:
    theme_rank = {
        _pick(t, "theme_id"): int(_pick(t, "rank") or 999)
        for t in seeds["themes"]
    }
    actions: list[dict[str, Any]] = []

    # 1. Zero-token checks (themes missing distribution or falsifier coverage)
    dist_ids = {_pick(r, "theme_id") for r in seeds["theme_distribution"]}
    fals_ids = {_pick(r, "theme_id") for r in seeds["theme_falsifiers"]}
    for t in seeds["themes"]:
        tid = _pick(t, "theme_id")
        if tid not in dist_ids or tid not in fals_ids:
            actions.append({
                "priority": 10 + theme_rank.get(tid, 99),
                "bucket": "zero_token_check",
                "target": tid,
                "action": "Run `mise run check` to fix missing distribution/falsifier coverage",
            })

    # 2. Awaiting primary disclosure (unconfirmed observables, ordered by theme rank)
    for o in seeds["theme_observables"]:
        st = (_pick(o, "evidence_status", "status") or "unverified").lower()
        if st in ("unverified", "missing", "needs_evidence", "pending"):
            tid = _pick(o, "theme_id")
            actions.append({
                "priority": 20 + theme_rank.get(tid, 99),
                "bucket": "awaiting_primary_disclosure",
                "target": f"{tid}:{_pick(o, 'observable_id')}",
                "action": f"Verify {_pick(o, 'metric', 'observable', 'what_to_observe')[:90]} via {_pick(o, 'next_primary_source', 'source') or 'primary filing'}",
            })

    # 3. Upstream data gaps (do NOT --apply automatically)
    for g in seeds["upstream_data_gaps"]:
        tid = _pick(g, "theme_id")
        actions.append({
            "priority": 40 + theme_rank.get(tid, 99),
            "bucket": "upstream_gap",
            "target": f"{tid}:{_pick(g, 'gap_id')}",
            "action": f"Dry-run `mise run upstream-issues -- --gap {_pick(g, 'gap_id')}` ({_pick(g, 'missing_observation', 'missing_metric', 'summary')[:70]})",
        })

    # 4. Human judgment (ASI claims or hold themes)
    for c in seeds["asi_bet_claims"]:
        st = (_pick(c, "evidence_status", "status") or "unverified").lower()
        if st in ("unverified", "hold", "hypothesis"):
            actions.append({
                "priority": 60,
                "bucket": "human_judgment",
                "target": f"asi_bet:{_pick(c, 'claim_id')}",
                "action": f"Review claim falsifier & primary evidence for {_pick(c, 'claim_id')}",
            })

    actions.sort(key=lambda a: (a["priority"], a["bucket"], a["target"]))
    return actions[:limit]


def _format_actions_text(actions: list[dict[str, Any]]) -> str:
    lines = [f"=== VOI actions (top {len(actions)}) ==="]
    for i, a in enumerate(actions, 1):
        lines.append(f"{i}. [{a['bucket']}] {a['target']} :: {a['action']}")
    return "\n".join(lines)


def _evaluate_synthetic_case(case_dir: Path) -> tuple[int, dict[str, Any]]:
    """Validate a theme seed directory (transfer/positive/negative contract).

    Returns (exit_code, report):
      0 = valid (and promoted if all positive criteria met)
      1 = contract/schema/evidence violation
      2 = missing directory / usage error
    """
    if not case_dir.exists() or not case_dir.is_dir():
        return 2, {"status": "error", "errors": [f"directory not found: {case_dir}"]}

    themes_path = case_dir / "themes.csv"
    if not themes_path.is_file():
        return 1, {"status": "invalid", "errors": ["missing required file: themes.csv"]}

    with themes_path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        cols = set(reader.fieldnames or [])
        missing_cols = [c for c in REQUIRED_THEME_COLS if c not in cols]
        if missing_cols:
            return 1, {"status": "invalid", "errors": [f"themes.csv missing columns: {missing_cols}"]}
        themes = list(reader)

    if not themes:
        return 1, {"status": "invalid", "errors": ["themes.csv contains 0 rows"]}

    errors: list[str] = []
    seen_ids: set[str] = set()
    for i, t in enumerate(themes, 1):
        tid = _pick(t, "theme_id")
        if not tid:
            errors.append(f"themes.csv row {i}: empty theme_id")
        elif tid in seen_ids:
            errors.append(f"themes.csv row {i}: duplicate theme_id '{tid}'")
        seen_ids.add(tid)
        if not _pick(t, "title", "theme_name"):
            errors.append(f"themes.csv row {i}: empty title")

    falsifiers = _read_csv(case_dir / "theme_falsifiers.csv")
    fals_by_theme = {_pick(r, "theme_id") for r in falsifiers if _pick(r, "condition", "falsifier", "trigger", "description")}
    for tid in seen_ids:
        if tid not in fals_by_theme:
            errors.append(f"theme '{tid}': missing falsifier in theme_falsifiers.csv")

    if errors:
        return 1, {"status": "invalid", "errors": errors}

    # Positive promotion check: if evidence + unit + moat + no active falsifier triggered -> validated
    dist_rows = _read_csv(case_dir / "theme_distribution.csv")
    obs_rows = _read_csv(case_dir / "theme_observables.csv")
    promoted: list[str] = []
    for tid in sorted(seen_ids):
        has_dist = any(
            _pick(d, "theme_id") == tid and _pick(d, "surviving_moat", "moat")
            for d in dist_rows
        )
        obs_for_t = [o for o in obs_rows if _pick(o, "theme_id") == tid]
        all_confirmed = bool(obs_for_t) and all(
            _pick(o, "evidence_status", "status").lower() in ("confirmed", "supported", "verified")
            and _pick(o, "unit")
            and _pick(o, "next_primary_source", "source", "source_url")
            for o in obs_for_t
        )
        has_triggered = any(
            _pick(f, "theme_id") == tid and _pick(f, "status", "state").lower() == "triggered"
            for f in falsifiers
        )
        if has_dist and all_confirmed and not has_triggered:
            promoted.append(tid)

    return 0, {
        "status": "valid",
        "themes": sorted(seen_ids),
        "promoted": promoted,
        "errors": [],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="0-token deterministic context & validation engine")
    sub = ap.add_subparsers(dest="action", required=True)

    p_map = sub.add_parser("map", help="Compact repository knowledge map")
    p_map.add_argument("--max-chars", type=int, default=4000)
    p_map.add_argument("--format", choices=("text", "json"), default="text")

    p_pack = sub.add_parser("pack", help="Semantic, cited, as_of-filtered context pack")
    p_pack.add_argument("target", help="Theme ID or query")
    p_pack.add_argument("--as-of", type=str, default=None, help="Cutoff YYYY-MM-DD (published_at <= as_of)")
    p_pack.add_argument("--max-chars", type=int, default=3500)
    p_pack.add_argument("--format", choices=("text", "json"), default="text")

    p_act = sub.add_parser("actions", help="VOI-ordered next actions")
    p_act.add_argument("--limit", type=int, default=8)
    p_act.add_argument("--format", choices=("text", "json"), default="text")

    p_val = sub.add_parser("validate-theme", help="Validate theme seed directory (exit 0/1/2)")
    p_val.add_argument("path", help="Directory containing themes.csv and related seed CSVs")
    p_val.add_argument("--format", choices=("text", "json"), default="json")

    args = ap.parse_args(argv)

    if args.action == "validate-theme":
        code, report = _evaluate_synthetic_case(Path(args.path))
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return code

    seeds = _load_seeds(SEEDS_DIR)

    if args.action == "map":
        data = _build_map(seeds)
        if args.format == "json":
            out = json.dumps(data, ensure_ascii=False, indent=2)
        else:
            out = _format_map_text(data)
        out, _ = _trim_payload(out, args.max_chars, "mise run ctx map --format json", "summary trimmed")
        print(out)
        return 0

    if args.action == "actions":
        data = _build_actions(seeds, limit=args.limit)
        if args.format == "json":
            print(json.dumps(data, ensure_ascii=False, indent=2))
        else:
            print(_format_actions_text(data))
        return 0

    if args.action == "pack":
        as_of_date: date | None = None
        if args.as_of:
            as_of_date = _parse_iso_date(args.as_of)
            if as_of_date is None:
                print(f"error: invalid --as-of date '{args.as_of}' (expected YYYY-MM-DD)", file=sys.stderr)
                return 2
        pack = _build_pack(seeds, args.target, as_of=as_of_date)
        if pack is None:
            print(f"error: no theme matched '{args.target}'", file=sys.stderr)
            return 2
        if args.format == "json":
            out = json.dumps(pack, ensure_ascii=False, indent=2)
        else:
            out = _format_pack_text(pack)
        out, _ = _trim_payload(
            out,
            args.max_chars,
            f"mise run ctx pack {args.target} --format json",
            "details trimmed; falsifiers/gaps prioritized",
        )
        print(out)
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
