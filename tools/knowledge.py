#!/usr/bin/env python3
"""Deterministic, zero-token context & validation engine for aschenbrenner.

Uses exact real schemas of seeds/*.csv. Fails loudly (exit 1) on missing
required columns rather than silently returning empty strings or zero counts.

Subcommands:
  map     [--max-chars N] [--format text|json]
  pack    <id|query> [--as-of YYYY-MM-DD] [--max-chars N] [--format text|json]
  actions [--limit N] [--format text|json]
  validate-theme <path> [--format text|json]

Exit codes (aligned with Kafstyler transfer-kit contract):
  0 = ok / valid
  1 = contract / schema / validation failure
  2 = usage / missing target error
"""
import argparse
import csv
import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SEEDS_DIR = ROOT / "seeds"
UNCONFIRMED_OBS_STATUSES = ("unconfirmed",)
UNVERIFIED_CLAIM_STATUSES = ("unconfirmed", "inference")

REQUIRED_SCHEMAS: dict[str, tuple[str, ...]] = {
    "themes": ("theme_id", "name", "rank", "status", "big_shift", "decision_cutoff", "next_review_trigger"),
    "theme_distribution": (
        "distribution_id", "theme_id", "scarce_function", "payer_and_paid_outcome",
        "free_distributor", "free_distribution_route", "remaining_moat", "evidence_status", "next_primary_source",
    ),
    "theme_stack_roles": ("role_id", "theme_id", "stack_layer", "role", "mechanism", "evidence_status"),
    "theme_observables": (
        "observable_id", "theme_id", "label", "observable", "confirm_condition",
        "falsify_condition", "evidence_status", "next_primary_source", "next_check",
    ),
    "theme_falsifiers": ("falsifier_id", "theme_id", "falsifier", "linked_observable_id", "falsifier_status", "evidence_status"),
    "theme_bet_links": ("link_id", "theme_id", "claim_id"),
    "theme_knowledge_links": ("link_id", "theme_id", "target_kind", "target_id", "relation"),
    "asi_bet": ("bet_id", "statement", "status", "decision_cutoff"),
    "asi_bet_claims": ("claim_id", "bet_id", "label", "claim", "evidence_status", "falsify_condition", "next_primary_source"),
    "asi_bet_falsifiers": ("falsifier_id", "bet_id", "linked_claim_id", "falsifier", "falsifier_status"),
    "evidence_events": (
        "event_id", "question_id", "hypothesis_id", "entity_id", "logical_event_id",
        "event_type", "source_uri", "source_unit", "scope", "valid_time", "known_time",
        "version", "corrects_event_id", "cancels_event_id", "value", "scenario",
    ),
    "defeaters": ("defeater_id", "hypothesis_id", "question_id", "target_scope", "falsifier_rule", "defeater_status", "source_uri"),
    "upstream_data_gaps": ("gap_id", "theme_id", "observable_id", "title", "missing_observation", "why_needed", "observed_at"),
}


class SchemaError(ValueError):
    """Raised when a required CSV or column is missing."""


def _read_csv_checked(path: Path, required_cols: tuple[str, ...] = (), *, must_exist: bool = False) -> list[dict[str, str]]:
    if not path.is_file():
        if must_exist:
            raise SchemaError(f"missing required seed file: {path.name}")
        return []
    with path.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        cols = set(reader.fieldnames or [])
        missing = [c for c in required_cols if c not in cols]
        if missing:
            raise SchemaError(f"{path.name} missing required column(s): {missing}")
        return list(reader)


def _load_seeds(seeds_dir: Path = SEEDS_DIR) -> dict[str, list[dict[str, str]]]:
    loaded: dict[str, list[dict[str, str]]] = {}
    for name, req in REQUIRED_SCHEMAS.items():
        loaded[name] = _read_csv_checked(seeds_dir / f"{name}.csv", req, must_exist=(name == "themes"))
    for opt in ("constraint_nodes", "causal_hypotheses", "review_lifecycles", "valuation_inputs"):
        loaded[opt] = _read_csv_checked(seeds_dir / f"{opt}.csv")
    return loaded


def _parse_date(val: str | None) -> date | None:
    if not val:
        return None
    s = val.strip()
    try:
        if len(s) == 10:
            return date.fromisoformat(s)
        ts = datetime.fromisoformat(s[:-1] + "+00:00" if s.endswith("Z") else s)
        return ts.astimezone(timezone.utc).date() if ts.tzinfo else ts.date()
    except ValueError:
        return None


def _trim(text: str, max_chars: int, refetch_cmd: str, note: str) -> tuple[str, bool]:
    if len(text) <= max_chars:
        return text, False
    footer = f"\n... [truncated to {max_chars} chars; {note}; refetch: {refetch_cmd}]"
    return text[: max(0, max_chars - len(footer))].rstrip() + footer, True


def _select_next(seeds: dict[str, list[dict[str, str]]], as_of: date, overlay_path: Path | None = None) -> dict[str, Any]:
    """Choose a deterministic next research item from observables and lifecycles."""
    themes = {r["theme_id"].strip(): r for r in seeds["themes"]}
    observables = list(seeds["theme_observables"])
    lifecycles = list(seeds["review_lifecycles"])
    if overlay_path:
        raw = overlay_path.read_text(encoding="utf-8")
        if overlay_path.suffix.lower() == ".json":
            data = json.loads(raw)
            observables.extend(data.get("theme_observables", []))
            lifecycles.extend(data.get("review_lifecycles", []))
        else:
            raise SchemaError("overlay must be a JSON file")
    candidates: list[dict[str, Any]] = []
    for row in observables:
        tid = row.get("theme_id", "").strip()
        if tid not in themes:
            continue
        due = themes[tid].get("decision_cutoff", "").strip()
        rank = _parse_rank(themes[tid].get("rank", ""))
        candidates.append(_candidate(row.get("observable_id", ""), "observable", tid, due, rank, as_of))
    for row in lifecycles:
        tid = row.get("theme_id", "").strip()
        if tid not in themes:
            continue
        due = row.get("due_date", "").strip() or themes[tid].get("decision_cutoff", "").strip()
        rank = _parse_rank(themes[tid].get("rank", ""))
        candidates.append(_candidate(row.get("question_id", "") or row.get("target", ""), "review_lifecycle", tid, due, rank, as_of))
    candidates.sort(key=lambda c: c["sort_key"])
    return {"selected": candidates[0] if candidates else None, "losers": candidates[1:] if candidates else []}


def _parse_rank(value: str) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 999


def _candidate(item_id: str, kind: str, theme_id: str, due: str, rank: int, as_of: date) -> dict[str, Any]:
    parsed = _parse_date(due)
    due = parsed.isoformat() if parsed else ""
    overdue = bool(parsed and parsed <= as_of)
    due_class = 0 if overdue else 1 if parsed else 2
    return {"id": item_id, "kind": kind, "theme_id": theme_id, "due_date": due, "rank": rank,
            "is_overdue": overdue, "sort_key": [rank, due_class, due or "9999-12-31", item_id]}


def _filter_evidence_as_of(events: list[dict[str, str]], as_of: date | None) -> tuple[list[dict[str, str]], int, int]:
    """Filter evidence_events by known_time <= as_of and resolve corrections/cancellations.

    Returns (active_events, excluded_future_count, superseded_or_cancelled_count).
    """
    excluded_future = 0
    eligible: list[dict[str, str]] = []
    for ev in events:
        kt = _parse_date(ev.get("known_time"))
        if as_of is not None and kt is not None and kt > as_of:
            excluded_future += 1
            continue
        eligible.append(ev)

    cancelled: set[str] = set()
    corrected: set[str] = set()
    for ev in eligible:
        if ev.get("cancels_event_id", "").strip():
            cancelled.add(ev["cancels_event_id"].strip())
        if ev.get("corrects_event_id", "").strip():
            corrected.add(ev["corrects_event_id"].strip())

    active = [
        ev for ev in eligible
        if ev["event_id"].strip() not in cancelled and ev["event_id"].strip() not in corrected
    ]
    superseded = len(eligible) - len(active)
    return active, excluded_future, superseded


def _build_map(seeds: dict[str, list[dict[str, str]]]) -> dict[str, Any]:
    themes = sorted(seeds["themes"], key=lambda r: int(r["rank"]))
    claims = seeds["asi_bet_claims"]
    observables = seeds["theme_observables"]
    falsifiers = seeds["theme_falsifiers"]
    gaps = seeds["upstream_data_gaps"]
    nodes = seeds["constraint_nodes"]
    lifecycles = seeds["review_lifecycles"]

    unconf_obs_by_theme: dict[str, int] = {}
    for o in observables:
        if o["evidence_status"].strip().lower() in UNCONFIRMED_OBS_STATUSES:
            tid = o["theme_id"]
            unconf_obs_by_theme[tid] = unconf_obs_by_theme.get(tid, 0) + 1

    unverified_claims = sum(
        1 for c in claims if c["evidence_status"].strip().lower() in UNVERIFIED_CLAIM_STATUSES
    )
    unconfirmed_observables = sum(unconf_obs_by_theme.values())
    hold_or_unverified = unverified_claims + unconfirmed_observables

    theme_rows = [
        {
            "rank": int(t["rank"]),
            "theme_id": t["theme_id"],
            "name": t["name"],
            "status": t["status"],
            "decision_cutoff": t["decision_cutoff"],
            "unconfirmed_observables": unconf_obs_by_theme.get(t["theme_id"], 0),
        }
        for t in themes
    ]
    next_actions = _build_actions(seeds, limit=1)
    return {
        "counts": {
            "themes": len(themes),
            "asi_bet_claims": len(claims),
            "unverified_claims": unverified_claims,
            "observables": len(observables),
            "unconfirmed_observables": unconfirmed_observables,
            "constraint_nodes": len(nodes),
            "theme_falsifiers": len(falsifiers),
            "upstream_data_gaps": len(gaps),
            "review_lifecycles": len(lifecycles),
            "hold_or_unverified": hold_or_unverified,
        },
        "themes": theme_rows,
        "top_next_action": next_actions[0] if next_actions else None,
    }


def _format_map_text(data: dict[str, Any]) -> str:
    c = data["counts"]
    lines = [
        "=== aschenbrenner 0-token map ===",
        (
            f"themes={c['themes']} claims={c['asi_bet_claims']}(unverified={c['unverified_claims']}) "
            f"obs={c['observables']}(unconfirmed={c['unconfirmed_observables']}) "
            f"nodes={c['constraint_nodes']} falsifiers={c['theme_falsifiers']} "
            f"upstream_gaps={c['upstream_data_gaps']} hold/unverified={c['hold_or_unverified']}"
        ),
        "Themes:",
    ]
    for t in data["themes"]:
        lines.append(
            f"  #{t['rank']} {t['theme_id']} [{t['status']}|unconf_obs={t['unconfirmed_observables']}] "
            f"{t['name']} (cutoff={t['decision_cutoff']})"
        )
    top = data.get("top_next_action")
    if top:
        lines.append(f"Top action [{top['bucket']}]: {top['target']} -> {top['action']}")
    return "\n".join(lines)


def _match_theme(seeds: dict[str, list[dict[str, str]]], query: str) -> dict[str, str] | None:
    q = query.strip().lower()
    for t in seeds["themes"]:
        if t["theme_id"].lower() == q:
            return t
    for t in seeds["themes"]:
        if q in f"{t['theme_id']} {t['name']} {t['big_shift']}".lower():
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
    tid = theme["theme_id"]

    dist_rows = [r for r in seeds["theme_distribution"] if r["theme_id"] == tid]
    role_rows = [r for r in seeds["theme_stack_roles"] if r["theme_id"] == tid]
    obs_rows = [r for r in seeds["theme_observables"] if r["theme_id"] == tid]
    fals_rows = [r for r in seeds["theme_falsifiers"] if r["theme_id"] == tid]
    gap_rows = [r for r in seeds["upstream_data_gaps"] if r["theme_id"] == tid]
    bet_links = [r for r in seeds["theme_bet_links"] if r["theme_id"] == tid]
    k_links = [r for r in seeds["theme_knowledge_links"] if r["theme_id"] == tid]
    linked_hyp_ids = {l["target_id"] for l in k_links if l["target_kind"] in ("hypothesis", "causal_hypothesis")}

    # Evidence events filtered by known_time <= as_of (and linked hypotheses when present)
    all_events = seeds["evidence_events"]
    if linked_hyp_ids:
        candidate_events = [e for e in all_events if e["hypothesis_id"] in linked_hyp_ids]
    else:
        candidate_events = []
    active_events, excluded_future, superseded_count = _filter_evidence_as_of(candidate_events, as_of)

    # Linked defeaters
    defeaters = [d for d in seeds["defeaters"] if d["hypothesis_id"] in linked_hyp_ids]

    unconfirmed_obs = [
        {
            "observable_id": o["observable_id"],
            "label": o["label"],
            "status": o["evidence_status"],
            "confirm_condition": o["confirm_condition"][:120],
            "next_primary_source": o["next_primary_source"][:120],
            "next_check": o["next_check"],
        }
        for o in obs_rows
        if o["evidence_status"].strip().lower() in UNCONFIRMED_OBS_STATUSES
    ]

    return {
        "target": {
            "theme_id": tid,
            "name": theme["name"],
            "rank": int(theme["rank"]),
            "status": theme["status"],
            "decision_cutoff": theme["decision_cutoff"],
            "as_of": as_of.isoformat() if as_of else None,
            "big_shift": theme["big_shift"],
            "next_review_trigger": theme["next_review_trigger"],
            "research_note": theme.get("research_note", ""),
        },
        "distribution": [
            {
                "scarce_function": d["scarce_function"],
                "payer_and_paid_outcome": d["payer_and_paid_outcome"],
                "free_distributor": d["free_distributor"],
                "free_distribution_route": d["free_distribution_route"],
                "remaining_moat": d["remaining_moat"],
                "evidence_status": d["evidence_status"],
                "next_primary_source": d["next_primary_source"],
            }
            for d in dist_rows
        ],
        "causal_roles": [
            {
                "role_id": r["role_id"],
                "stack_layer": r["stack_layer"],
                "role": r["role"],
                "mechanism": r["mechanism"],
                "evidence_status": r["evidence_status"],
            }
            for r in role_rows
        ],
        "evidence_events": [
            {
                "event_id": e["event_id"],
                "entity_id": e["entity_id"],
                "event_type": e["event_type"],
                "known_time": e["known_time"],
                "valid_time": e["valid_time"],
                "value": e["value"],
                "source_unit": e["source_unit"],
                "scope": e["scope"],
                "source_uri": e["source_uri"],
            }
            for e in active_events
        ],
        "excluded_future_count": excluded_future,
        "superseded_or_cancelled_count": superseded_count,
        "falsifiers": [
            {
                "falsifier_id": f["falsifier_id"],
                "falsifier": f["falsifier"],
                "falsifier_status": f["falsifier_status"],
                "evidence_status": f["evidence_status"],
                "linked_observable_id": f["linked_observable_id"],
            }
            for f in fals_rows
        ],
        "defeaters": [
            {
                "defeater_id": d["defeater_id"],
                "target_scope": d["target_scope"],
                "falsifier_rule": d["falsifier_rule"],
                "defeater_status": d["defeater_status"],
                "source_uri": d["source_uri"],
            }
            for d in defeaters
        ],
        "observables_total": len(obs_rows),
        "unconfirmed_observables": unconfirmed_obs,
        "upstream_gaps": [
            {
                "gap_id": g["gap_id"],
                "title": g["title"],
                "missing_observation": g["missing_observation"][:160],
                "observed_at": g["observed_at"],
            }
            for g in gap_rows
        ],
        "bet_links": [b["claim_id"] for b in bet_links],
    }


def _format_pack_text(p: dict[str, Any]) -> str:
    t = p["target"]
    lines = [
        f"=== pack: {t['theme_id']} (#{t['rank']} {t['status']}) ===",
        f"Name: {t['name']}",
        f"Cutoff: {t['decision_cutoff']} | as_of: {t['as_of'] or 'latest'} | excluded_future={p['excluded_future_count']} | superseded={p['superseded_or_cancelled_count']}",
        f"Shift: {t['big_shift'][:220]}",
    ]
    if p["distribution"]:
        d = p["distribution"][0]
        lines.extend([
            f"Distribution [{d['evidence_status']}]:",
            f"  scarce: {d['scarce_function'][:140]}",
            f"  payer/metric: {d['payer_and_paid_outcome'][:160]}",
            f"  free: {d['free_distributor'][:100]} via {d['free_distribution_route'][:100]}",
            f"  moat: {d['remaining_moat'][:140]}",
        ])
    if p["causal_roles"]:
        lines.append(f"Causal roles ({len(p['causal_roles'])}):")
        for r in p["causal_roles"][:6]:
            lines.append(f"  - [{r['role']}] {r['stack_layer']} ({r['evidence_status']}): {r['mechanism'][:120]}")
    if p["evidence_events"]:
        lines.append(f"Evidence events (known_time <= as_of, {len(p['evidence_events'])}):")
        for e in p["evidence_events"]:
            lines.append(
                f"  - {e['event_id']} {e['entity_id']} {e['value']} {e['source_unit']} "
                f"[{e['scope']}] known={e['known_time']} src={e['source_uri']}"
            )
    if p["defeaters"]:
        lines.append(f"Defeaters ({len(p['defeaters'])}):")
        for d in p["defeaters"][:4]:
            lines.append(f"  - {d['defeater_id']} [{d['defeater_status']}] {d['target_scope']}: {d['falsifier_rule'][:120]}")
    if p["falsifiers"]:
        lines.append(f"Active falsifiers ({len(p['falsifiers'])}):")
        for f in p["falsifiers"][:5]:
            lines.append(f"  - {f['falsifier_id']} [{f['falsifier_status']}]: {f['falsifier'][:130]}")
    lines.append(f"Observables: total={p['observables_total']}, unconfirmed={len(p['unconfirmed_observables'])}")
    for o in p["unconfirmed_observables"][:4]:
        lines.append(f"  - {o['observable_id']} {o['label']}: next={o['next_primary_source'][:100]}")
    if p["upstream_gaps"]:
        lines.append(f"Upstream gaps ({len(p['upstream_gaps'])}):")
        for g in p["upstream_gaps"]:
            lines.append(f"  - {g['gap_id']} ({g['observed_at']}): {g['title']}")
    return "\n".join(lines)


def _build_actions(seeds: dict[str, list[dict[str, str]]], limit: int = 8) -> list[dict[str, Any]]:
    rank_of = {t["theme_id"]: int(t["rank"]) for t in seeds["themes"]}
    actions: list[dict[str, Any]] = []

    dist_ids = {r["theme_id"] for r in seeds["theme_distribution"]}
    fals_ids = {r["theme_id"] for r in seeds["theme_falsifiers"]}
    for t in seeds["themes"]:
        tid = t["theme_id"]
        if tid not in dist_ids or tid not in fals_ids:
            actions.append({
                "priority": 10 + rank_of.get(tid, 99),
                "bucket": "zero_token_check",
                "target": tid,
                "action": "Run `mise run check` to fix missing distribution/falsifier coverage",
            })

    for o in seeds["theme_observables"]:
        if o["evidence_status"].strip().lower() in UNCONFIRMED_OBS_STATUSES:
            tid = o["theme_id"]
            actions.append({
                "priority": 20 + rank_of.get(tid, 99),
                "bucket": "awaiting_primary_disclosure",
                "target": f"{tid}:{o['observable_id']}",
                "action": f"{o['label']} via {o['next_primary_source'][:90]}",
            })

    for g in seeds["upstream_data_gaps"]:
        tid = g["theme_id"]
        actions.append({
            "priority": 40 + rank_of.get(tid, 99),
            "bucket": "upstream_gap",
            "target": f"{tid}:{g['gap_id']}",
            "action": f"Dry-run `mise run upstream-issues -- --gap {g['gap_id']}` ({g['title'][:70]})",
        })

    for c in seeds["asi_bet_claims"]:
        if c["evidence_status"].strip().lower() in UNVERIFIED_CLAIM_STATUSES:
            actions.append({
                "priority": 60,
                "bucket": "human_judgment",
                "target": f"asi_bet:{c['claim_id']}",
                "action": f"{c['label']} ({c['evidence_status']}): {c['next_primary_source'][:80]}",
            })

    actions.sort(key=lambda a: (a["priority"], a["bucket"], a["target"]))
    return actions[:limit]


def _format_actions_text(actions: list[dict[str, Any]]) -> str:
    lines = [f"=== VOI actions (top {len(actions)}) ==="]
    for i, a in enumerate(actions, 1):
        lines.append(f"{i}. [{a['bucket']}] {a['target']} :: {a['action']}")
    return "\n".join(lines)


def _evaluate_theme_dir(case_dir: Path) -> tuple[int, dict[str, Any]]:
    """Validate a theme seed directory using exact repository CSV headers.

    Returns (exit_code, report):
      0 = valid (promoted if all positive evidence & moat criteria met)
      1 = contract / schema / evidence failure
      2 = usage / missing directory error
    """
    if not case_dir.exists() or not case_dir.is_dir():
        return 2, {"status": "error", "errors": [f"directory not found: {case_dir}"]}

    try:
        themes = _read_csv_checked(case_dir / "themes.csv", REQUIRED_SCHEMAS["themes"], must_exist=True)
        falsifiers = _read_csv_checked(case_dir / "theme_falsifiers.csv", REQUIRED_SCHEMAS["theme_falsifiers"])
        dist_rows = _read_csv_checked(case_dir / "theme_distribution.csv", REQUIRED_SCHEMAS["theme_distribution"])
        obs_rows = _read_csv_checked(case_dir / "theme_observables.csv", REQUIRED_SCHEMAS["theme_observables"])
    except SchemaError as exc:
        return 1, {"status": "invalid", "errors": [str(exc)]}

    if not themes:
        return 1, {"status": "invalid", "errors": ["themes.csv contains 0 rows"]}

    errors: list[str] = []
    seen_ids: set[str] = set()
    for i, t in enumerate(themes, 1):
        tid = t["theme_id"].strip()
        if not tid:
            errors.append(f"themes.csv row {i}: empty theme_id")
        elif tid in seen_ids:
            errors.append(f"themes.csv row {i}: duplicate theme_id '{tid}'")
        seen_ids.add(tid)
        if not t["name"].strip():
            errors.append(f"themes.csv row {i}: empty name")

    fals_by_theme = {r["theme_id"].strip() for r in falsifiers if r["falsifier"].strip()}
    for tid in sorted(seen_ids):
        if tid not in fals_by_theme:
            errors.append(f"theme '{tid}': missing falsifier in theme_falsifiers.csv")

    if errors:
        return 1, {"status": "invalid", "errors": errors}

    promoted: list[str] = []
    for tid in sorted(seen_ids):
        has_moat = any(d["theme_id"].strip() == tid and d["remaining_moat"].strip() for d in dist_rows)
        obs_t = [o for o in obs_rows if o["theme_id"].strip() == tid]
        all_confirmed = bool(obs_t) and all(
            o["evidence_status"].strip().lower() in ("confirmed", "supported", "verified")
            and o["next_primary_source"].strip()
            for o in obs_t
        )
        triggered = any(
            f["theme_id"].strip() == tid and f["falsifier_status"].strip().lower() == "triggered"
            for f in falsifiers
        )
        if has_moat and all_confirmed and not triggered:
            promoted.append(tid)

    return 0, {"status": "valid", "themes": sorted(seen_ids), "promoted": promoted, "errors": []}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="0-token deterministic context & validation engine")
    sub = ap.add_subparsers(dest="action", required=True)

    p_map = sub.add_parser("map", help="Compact repository knowledge map")
    p_map.add_argument("--max-chars", type=int, default=4000)
    p_map.add_argument("--format", choices=("text", "json"), default="text")

    p_pack = sub.add_parser("pack", help="Semantic, cited, as_of-filtered context pack")
    p_pack.add_argument("target", help="Theme ID or query")
    p_pack.add_argument("--as-of", type=str, default=None, help="Cutoff YYYY-MM-DD (known_time <= as_of)")
    p_pack.add_argument("--max-chars", type=int, default=3800)
    p_pack.add_argument("--format", choices=("text", "json"), default="text")

    p_act = sub.add_parser("actions", help="VOI-ordered next actions")
    p_act.add_argument("--limit", type=int, default=8)
    p_act.add_argument("--format", choices=("text", "json"), default="text")

    p_sel = sub.add_parser("select-next", help="Select next research item deterministically")
    p_sel.add_argument("--as-of", required=True)
    p_sel.add_argument("--overlay")
    p_sel.add_argument("--json", action="store_true")

    p_val = sub.add_parser("validate-theme", help="Validate theme seed directory (exit 0/1/2)")
    p_val.add_argument("path", help="Directory containing themes.csv and related seed CSVs")

    args = ap.parse_args(argv)

    if args.action == "validate-theme":
        code, report = _evaluate_theme_dir(Path(args.path))
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return code

    try:
        seeds = _load_seeds(SEEDS_DIR)
    except SchemaError as exc:
        print(f"schema error: {exc}", file=sys.stderr)
        return 1

    if args.action == "map":
        data = _build_map(seeds)
        out = json.dumps(data, ensure_ascii=False, indent=2) if args.format == "json" else _format_map_text(data)
        out, _ = _trim(out, args.max_chars, "mise run ctx map --format json", "summary trimmed")
        print(out)
        return 0

    if args.action == "actions":
        data = _build_actions(seeds, limit=args.limit)
        print(json.dumps(data, ensure_ascii=False, indent=2) if args.format == "json" else _format_actions_text(data))
        return 0

    if args.action == "select-next":
        as_of_date = _parse_date(args.as_of)
        if as_of_date is None or len(args.as_of) != 10:
            print("error: invalid --as-of date (expected YYYY-MM-DD)", file=sys.stderr)
            return 2
        try:
            data = _select_next(seeds, as_of_date, Path(args.overlay) if args.overlay else None)
        except (SchemaError, ValueError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 1
        print(json.dumps(data, sort_keys=True, ensure_ascii=False, indent=2))
        return 0

    if args.action == "pack":
        as_of_date: date | None = None
        if args.as_of:
            as_of_date = _parse_date(args.as_of)
            if as_of_date is None:
                print(f"error: invalid --as-of date '{args.as_of}' (expected YYYY-MM-DD)", file=sys.stderr)
                return 2
        pack = _build_pack(seeds, args.target, as_of=as_of_date)
        if pack is None:
            print(f"error: no theme matched '{args.target}'", file=sys.stderr)
            return 2
        out = json.dumps(pack, ensure_ascii=False, indent=2) if args.format == "json" else _format_pack_text(pack)
        out, _ = _trim(out, args.max_chars, f"mise run ctx pack {args.target} --format json", "details trimmed")
        print(out)
        return 0


if __name__ == "__main__":
    raise SystemExit(main())
