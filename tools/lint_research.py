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


def lint(path):
    opening, metadata, body = re.split(r"(?m)^---[ \t]*\n", path.read_text(encoding="utf-8"), maxsplit=2)
    if opening:
        raise ValueError("frontmatter must come first")
    if re.search(r"\[\[", body):
        raise ValueError("use Markdown links rather than vault-only Wikilinks")
    note = yaml.load(metadata, Loader=UniqueLoader)
    if not isinstance(note, dict) or note.get("type") != "Research":
        raise ValueError("missing Research type")
    cutoff = ordinal(note[PREFIX + "cutoff-date"])
    question = note[PREFIX + "question-id"]
    if not isinstance(question, str) or not re.fullmatch("[a-z][a-z0-9-]*", question):
        raise ValueError("invalid question id")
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
        ids = ", ".join(key for key, day in evidence if day == invalid_day)
        raise ValueError(f"{ids}: evidence is on or after the decision day")
    if result.returncode:
        raise ValueError(result.stderr.strip() or result.stdout.strip() or "Lean rejected the inputs")
    return question, cutoff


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
    seen = set()
    for path in notes:
        try:
            question, cutoff = lint(path)
            if question in seen:
                raise ValueError(f"duplicate question ID: {question}")
            seen.add(question)
            if question in inputs and ordinal(inputs[question]["information_cutoff"]) + 1 != cutoff:
                raise ValueError(f"{question}: dbt evidence date must equal the last admitted day")
        except (KeyError, ValueError, TypeError, OSError, yaml.YAMLError) as error:
            sys.exit(f"{path.relative_to(ROOT)}: {error}")
    if missing := inputs.keys() - seen:
        sys.exit(f"dbt input has no OKF note: {sorted(missing)}")
    print(f"{len(notes)} research note(s), {len(rows)} dbt input(s): pass")


if __name__ == "__main__":
    main()
