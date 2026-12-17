"""Render deterministic OKF views from the canonical CSV inputs."""
import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def rows(name, key):
    with (ROOT / "seeds" / name).open(encoding="utf-8", newline="") as source:
        return sorted(csv.DictReader(source), key=lambda row: row[key])

def render():
    output = {}

    def reserve(key):
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", key) or key == "index" or key + ".md" in output:
            raise ValueError(f"Invalid or duplicate generated ID: {key}")
    index = ["# 構造化知識", ""]
    for row in rows("causal_hypotheses.csv", "hypothesis_id"):
        key = row["hypothesis_id"]
        reserve(key)
        title = row["mechanism"]
        output[key + ".md"] = (
            "---\ntype: Mechanism\ndescription: " + json.dumps(title, ensure_ascii=False)
            + "\nstatus: draft\n---\n\n# " + title
            + "\n\n## 必要な観測\n\n" + row["required_observation"]
            + "\n\n## 反証条件\n\n" + row["falsifier"]
            + "\n\n[構造化入力](../seeds/causal_hypotheses.csv)\n"
        )
        index.append(f"* [{title}]({key}.md) - 因果仮説")
    for row in rows("constraint_nodes.csv", "constraint_node_id"):
        key = row["constraint_node_id"]
        reserve(key)
        title = row["description"]
        output[key + ".md"] = (
            "---\ntype: Constraint\ndescription: " + json.dumps(title, ensure_ascii=False)
            + "\nstatus: draft\n---\n\n# " + title
            + "\n\n[因果仮説](" + row["hypothesis_id"] + ".md)"
            + "\n\n[構造化入力](../seeds/constraint_nodes.csv)\n"
        )
        index.append(f"* [{title}]({key}.md) - 制約ノード")
    output["index.md"] = "\n".join(index) + "\n"
    return output

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    directory = ROOT / "generated"
    expected = render()
    actual = {p.name for p in directory.glob("*.md")}
    stale = actual - expected.keys()
    for name, content in expected.items():
        path = directory / name
        data = content.encode("utf-8")
        if path.exists() and path.read_bytes() == data:
            continue
        if args.check:
            raise SystemExit(f"Stale generated view: {name}")
        directory.mkdir(exist_ok=True)
        path.write_bytes(data)
    if stale and args.check:
        raise SystemExit(f"Obsolete generated views require removal: {sorted(stale)}")
    for name in sorted(stale):
        (directory / name).unlink()

if __name__ == "__main__":
    main()
