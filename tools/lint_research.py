# /// script
# requires-python = ">=3.10"
# dependencies = ["PyYAML==6.0.3"]
# ///
"""Lint the local research contract, not the truth of the source documents."""
import csv
import re
import subprocess
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "x-aschenbrenner-"
ALLOWED_TYPES = {"Research", "ConstraintStudy", "ThesisReview"}
ALLOWED_POLARITIES = {"support", "extend", "qualify", "refute", "background"}
ALLOWED_THEME_STATUSES = {"有力・保留", "保留", "確認済み", "反証", "終了"}
ALLOWED_EVIDENCE_STATUSES = {
    "confirmed_primary", "partial_primary", "indirect_primary",
    "external_claim", "inference", "unconfirmed",
}
ALLOWED_ROLES = {"beneficiary", "payer", "substitute", "commoditized"}
ALLOWED_FALSIFIER_STATUSES = {"open", "triggered", "cleared"}
ALLOWED_TARGET_KINDS = {"hypothesis", "constraint_node", "application"}
THEME_FIELDS = {
    "themes.csv": "theme_id,name,rank,status,big_shift,decision_cutoff,next_review_trigger,research_note",
    "theme_stack_roles.csv": "role_id,theme_id,stack_layer,role,mechanism,evidence_status",
    "theme_observables.csv": "observable_id,theme_id,label,observable,why_it_matters,confirm_condition,"
                             "falsify_condition,evidence_status,next_primary_source,next_check",
    "theme_falsifiers.csv": "falsifier_id,theme_id,falsifier,linked_observable_id,falsifier_status,evidence_status",
    "theme_knowledge_links.csv": "link_id,theme_id,target_kind,target_id,relation",
}


class UniqueLoader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        keys = [self.construct_object(key) for key, _ in node.value]
        if len(set(keys)) != len(keys):
            raise ValueError("duplicate key")
        return super().construct_mapping(node, deep)


def ordinal(value):
    if isinstance(value, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return date.fromisoformat(value).toordinal()
    raise ValueError("date must be a quoted YYYY-MM-DD")


def lint_sources(note, cutoff):
    ids, evidence = set(), []
    for source in note["sources"]:
        key = source["id"]
        if not re.fullmatch("[a-z][a-z0-9-]*", key) or key in ids:
            raise ValueError(f"invalid or duplicate source id: {key}")
        ids.add(key)
        url = urlsplit(source["resource"])
        if url.scheme != "https" or not url.hostname:
            raise ValueError(f"{key}: HTTPS source URL required")
        published = ordinal(source[PREFIX + "publication-date"])
        role = source[PREFIX + "role"]
        if role == "evidence":
            evidence.append((key, published))
        elif role not in {"thesis", "transfer"}:
            raise ValueError(f"{key}: unknown source role")
    if not evidence:
        raise ValueError("no decision-time evidence")
    result = subprocess.run(["lean", "--run", str(ROOT / "rules/AsOf.lean"),
                             str(cutoff), *(str(day) for _, day in evidence)],
                            cwd=ROOT, text=True, capture_output=True)
    if result.returncode == 1 and result.stderr.strip().isdigit():
        invalid_day = int(result.stderr.strip())
        bad_ids = ", ".join(key for key, day in evidence if day == invalid_day)
        raise ValueError(f"{bad_ids}: evidence is on or after the decision day")
    if result.returncode:
        raise ValueError(result.stderr.strip() or result.stdout.strip() or "Lean rejected the inputs")


def lint(path):
    opening, metadata, body = re.split(r"(?m)^---[ \t]*\n", path.read_text(encoding="utf-8"), maxsplit=2)
    if opening:
        raise ValueError("frontmatter must come first")
    if re.search(r"\[\[", body):
        raise ValueError("use Markdown links rather than vault-only Wikilinks")
    note = yaml.load(metadata, Loader=UniqueLoader)
    if not isinstance(note, dict) or note.get("type") not in ALLOWED_TYPES:
        raise ValueError(f"type must be one of {sorted(ALLOWED_TYPES)}")
    note_type = note["type"]
    cutoff = ordinal(note[PREFIX + "cutoff-date"])
    lint_sources(note, cutoff)
    if note_type == "Research":
        question = note[PREFIX + "question-id"]
        if not isinstance(question, str) or not re.fullmatch("[a-z][a-z0-9-]*", question):
            raise ValueError("invalid question id")
        return note_type, question, cutoff
    study_id = note.get("id") or path.stem
    if not isinstance(study_id, str) or not re.fullmatch("[a-z][a-z0-9-]*", study_id):
        raise ValueError("invalid study id")
    return note_type, study_id, cutoff


def lint_reviews(research_questions):
    with (ROOT / "seeds/review_lifecycles.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    reviews = {row["question_id"]: row for row in rows}
    if len(reviews) != len(rows):
        sys.exit("Duplicate question_id in review_lifecycles.csv")
    if missing := research_questions - reviews.keys():
        sys.exit(f"Research question missing from review_lifecycles.csv: {sorted(missing)}")
    for qid, row in reviews.items():
        ordinal(row["started_at"])
        flags = [row[f] for f in ("material_impact", "uncertainty_open", "new_evidence_expected", "sustainable_cadence")]
        if any(v not in {"true", "false"} for v in flags):
            sys.exit(f"review_lifecycles.csv:{qid}: boolean flags must be true/false")
        if row["review_status"] == "active":
            if any(v != "true" for v in flags) or row["closed_at"] or row["close_reason"]:
                sys.exit(f"review_lifecycles.csv:{qid}: active review requires all 4 conditions true and empty close fields")
        elif row["review_status"] == "closed":
            ordinal(row["closed_at"])
            if not row["close_reason"].strip():
                sys.exit(f"review_lifecycles.csv:{qid}: closed review requires close_reason")
        else:
            sys.exit(f"review_lifecycles.csv:{qid}: invalid review_status")


def lint_evidence_seed():
    with (ROOT / "seeds/evidence_events.csv").open(encoding="utf-8", newline="") as source:
        for n, row in enumerate(csv.DictReader(source), 2):
            url = urlsplit(row["source_uri"])
            if url.scheme != "https" or not url.hostname:
                sys.exit(f"evidence_events.csv:{n}: production seed requires https:// source_uri")
            if row["polarity"] not in ALLOWED_POLARITIES:
                sys.exit(f"evidence_events.csv:{n}: invalid polarity {row['polarity']}")


def seed_rows(name):
    fields = THEME_FIELDS[name].split(",")
    with (ROOT / "seeds" / name).open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source, strict=True)
        if reader.fieldnames != fields:
            sys.exit(f"{name}: invalid column contract")
        rows = list(reader)
    for n, row in enumerate(rows, 2):
        if set(row) != set(fields) or any(
            row[field] is None or not row[field] or row[field].strip() != row[field]
            for field in fields
        ):
            sys.exit(f"{name}:{n}: missing or invalid field")
    return rows


def seed_ids(name, field):
    with (ROOT / "seeds" / name).open(encoding="utf-8", newline="") as source:
        return {row[field] for row in csv.DictReader(source)}


def lint_themes(study_cutoffs):
    themes = seed_rows("themes.csv")
    ranks = []
    for row in themes:
        theme_id = row["theme_id"]
        if not re.fullmatch("[a-z][a-z0-9-]*", theme_id):
            sys.exit(f"themes.csv: invalid theme_id {theme_id}")
        if not re.fullmatch(r"\d+", row["rank"]):
            sys.exit(f"themes.csv:{theme_id}: rank must be an integer")
        ranks.append(int(row["rank"]))
        if row["status"] not in ALLOWED_THEME_STATUSES:
            sys.exit(f"themes.csv:{theme_id}: invalid status")
        expected_note = f"research/themes/{theme_id}.md"
        if row["research_note"] != expected_note or not (ROOT / expected_note).is_file():
            sys.exit(f"themes.csv:{theme_id}: research_note must exist at {expected_note}")
        if theme_id not in study_cutoffs:
            sys.exit(f"themes.csv:{theme_id}: missing research theme note")
        if study_cutoffs[theme_id] != ordinal(row["decision_cutoff"]):
            sys.exit(f"themes.csv:{theme_id}: decision_cutoff must equal research note cutoff date")
    theme_ids = [row["theme_id"] for row in themes]
    if len(theme_ids) != len(set(theme_ids)):
        sys.exit("themes.csv: duplicate theme_id")
    if sorted(ranks) != list(range(1, len(themes) + 1)):
        sys.exit("themes.csv: ranks must be unique and contiguous from 1")
    if len(themes) != 4 or not any(
        row["theme_id"] == "robot-intelligence" and row["rank"] == "1" for row in themes
    ):
        sys.exit("themes.csv: expected 4 themes with robot-intelligence ranked 1")
    theme_set = set(theme_ids)
    note_ids = {p.stem for p in (ROOT / "research/themes").glob("*.md")}
    if note_ids - theme_set:
        sys.exit(f"research/themes note missing from themes.csv: {sorted(note_ids - theme_set)}")

    roles = seed_rows("theme_stack_roles.csv")
    roles_by_theme = {theme_id: set() for theme_id in theme_set}
    for row in roles:
        if row["theme_id"] not in theme_set:
            sys.exit(f"theme_stack_roles.csv:{row['role_id']}: unknown theme_id")
        if row["role"] not in ALLOWED_ROLES:
            sys.exit(f"theme_stack_roles.csv:{row['role_id']}: invalid role")
        if row["evidence_status"] not in ALLOWED_EVIDENCE_STATUSES:
            sys.exit(f"theme_stack_roles.csv:{row['role_id']}: invalid evidence_status")
        roles_by_theme[row["theme_id"]].add(row["role"])

    observables = seed_rows("theme_observables.csv")
    observable_theme = {}
    observable_counts = {theme_id: 0 for theme_id in theme_set}
    for row in observables:
        observable_id = row["observable_id"]
        if observable_id in observable_theme:
            sys.exit(f"theme_observables.csv: duplicate observable_id {observable_id}")
        if row["theme_id"] not in theme_set:
            sys.exit(f"theme_observables.csv:{observable_id}: unknown theme_id")
        if row["evidence_status"] not in ALLOWED_EVIDENCE_STATUSES:
            sys.exit(f"theme_observables.csv:{observable_id}: invalid evidence_status")
        observable_theme[observable_id] = row["theme_id"]
        observable_counts[row["theme_id"]] += 1

    falsifiers = seed_rows("theme_falsifiers.csv")
    falsifier_counts = {theme_id: 0 for theme_id in theme_set}
    has_open_falsifier = {theme_id: False for theme_id in theme_set}
    for row in falsifiers:
        falsifier_id = row["falsifier_id"]
        if row["theme_id"] not in theme_set:
            sys.exit(f"theme_falsifiers.csv:{falsifier_id}: unknown theme_id")
        if observable_theme.get(row["linked_observable_id"]) != row["theme_id"]:
            sys.exit(f"theme_falsifiers.csv:{falsifier_id}: linked observable must belong to same theme")
        if row["falsifier_status"] not in ALLOWED_FALSIFIER_STATUSES:
            sys.exit(f"theme_falsifiers.csv:{falsifier_id}: invalid falsifier_status")
        if row["evidence_status"] not in ALLOWED_EVIDENCE_STATUSES:
            sys.exit(f"theme_falsifiers.csv:{falsifier_id}: invalid evidence_status")
        falsifier_counts[row["theme_id"]] += 1
        if row["falsifier_status"] == "open":
            has_open_falsifier[row["theme_id"]] = True

    targets = {
        "hypothesis": seed_ids("causal_hypotheses.csv", "hypothesis_id"),
        "constraint_node": seed_ids("constraint_nodes.csv", "constraint_node_id"),
        "application": seed_ids("hypothesis_applications.csv", "application_id"),
    }
    links = seed_rows("theme_knowledge_links.csv")
    link_counts = {theme_id: 0 for theme_id in theme_set}
    seen_links = set()
    for row in links:
        link_id = row["link_id"]
        if row["theme_id"] not in theme_set:
            sys.exit(f"theme_knowledge_links.csv:{link_id}: unknown theme_id")
        if row["target_kind"] not in ALLOWED_TARGET_KINDS:
            sys.exit(f"theme_knowledge_links.csv:{link_id}: invalid target_kind")
        if row["target_id"] not in targets[row["target_kind"]]:
            sys.exit(f"theme_knowledge_links.csv:{link_id}: unknown target_id")
        triple = (row["theme_id"], row["target_kind"], row["target_id"])
        if triple in seen_links:
            sys.exit(f"theme_knowledge_links.csv:{link_id}: duplicate theme link")
        seen_links.add(triple)
        link_counts[row["theme_id"]] += 1

    for theme_id in sorted(theme_set):
        if roles_by_theme[theme_id] != ALLOWED_ROLES:
            sys.exit(f"themes.csv:{theme_id}: stack roles must cover all four roles")
        if observable_counts[theme_id] == 0:
            sys.exit(f"themes.csv:{theme_id}: at least one observable is required")
        if falsifier_counts[theme_id] == 0 or not has_open_falsifier[theme_id]:
            sys.exit(f"themes.csv:{theme_id}: at least one open falsifier is required")
        if link_counts[theme_id] == 0:
            sys.exit(f"themes.csv:{theme_id}: at least one knowledge link is required")
    return len(themes)


def main():
    paths = sorted((ROOT / "research").rglob("*.md"))
    notes = [p for p in paths if p.name not in {"index.md", "log.md"}]
    if not notes:
        sys.exit("No research notes")
    with (ROOT / "seeds/comparison_inputs.csv").open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    inputs = {row["question_id"]: row for row in rows}
    if len(inputs) != len(rows):
        sys.exit("Duplicate dbt question ID")
    seen_research, seen_studies, study_cutoffs = set(), set(), {}
    for path in notes:
        try:
            note_type, ident, cutoff = lint(path)
            if note_type == "Research":
                if ident in seen_research:
                    raise ValueError(f"duplicate question ID: {ident}")
                seen_research.add(ident)
                if ident in inputs and ordinal(inputs[ident]["information_cutoff"]) + 1 != cutoff:
                    raise ValueError(f"{ident}: dbt evidence date must equal the last admitted day")
            else:
                if ident in seen_studies:
                    raise ValueError(f"duplicate study ID: {ident}")
                seen_studies.add(ident)
                study_cutoffs[ident] = cutoff
        except (KeyError, ValueError, TypeError, OSError, yaml.YAMLError) as error:
            sys.exit(f"{path.relative_to(ROOT)}: {error}")
    if missing := inputs.keys() - seen_research:
        sys.exit(f"dbt input has no OKF Research note: {sorted(missing)}")
    lint_reviews(seen_research)
    lint_evidence_seed()
    theme_count = lint_themes(study_cutoffs)
    print(f"{len(seen_research)} Research, {len(seen_studies)} study note(s), "
          f"{len(rows)} dbt input(s), {theme_count} theme(s): pass")


if __name__ == "__main__":
    main()
