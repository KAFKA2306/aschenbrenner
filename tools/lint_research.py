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
    seen_research, seen_studies = set(), set()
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
        except (KeyError, ValueError, TypeError, OSError, yaml.YAMLError) as error:
            sys.exit(f"{path.relative_to(ROOT)}: {error}")
    if missing := inputs.keys() - seen_research:
        sys.exit(f"dbt input has no OKF Research note: {sorted(missing)}")
    lint_reviews(seen_research)
    lint_evidence_seed()
    print(f"{len(seen_research)} Research, {len(seen_studies)} study note(s), {len(rows)} dbt input(s): pass")


if __name__ == "__main__":
    main()
