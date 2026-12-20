# /// script
# requires-python = ">=3.10"
# dependencies = ["duckdb==2.0.1", "PyYAML==6.0.3"]
# ///
"""Deterministic, disposable index of committed OKF metadata and heading locations."""
import argparse
from datetime import date, datetime, timezone
import json
import posixpath
from pathlib import Path
import re
import subprocess
import sys

import duckdb
import yaml

ROOT = Path(__file__).resolve().parents[1]
SCOPES = ("procedures", "research", "generated")
PREFIX = "x-aschenbrenner-"
INDEX_RULES_VERSION = "utc1:"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode()


def raw_note(head, path):
    return git("show", f"{head}:{path}")


def jsonline(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"), default=str)


def yaml_note(raw):
    parts = re.split(r"(?m)^---[ \t]*\n", raw, maxsplit=2)
    if len(parts) != 3 or parts[0]:
        return {}, 1
    meta = yaml.safe_load(parts[1])
    return (meta if isinstance(meta, dict) else {}), parts[1].count("\n") + 3


def scope(paths):
    return {p for p in paths if p.endswith(".md") and Path(p).name not in {"index.md", "log.md"}}


def section_bounds(raw, first):
    lines = raw.splitlines()
    starts = []
    seen = {}
    for i in range(first, len(lines) + 1):
        match = re.match(r"^(#{1,6}) +(.+?)\s*#*$", lines[i - 1])
        if not match:
            continue
        title = match[2]
        base = re.sub(r"[^\w-]+", "-", title.lower()).strip("-") or "section"
        seen[base] = seen.get(base, 0) + 1
        slug = base if seen[base] == 1 else f"{base}-{seen[base]}"
        starts.append((slug, title, i))
    return [(slug, title, start, starts[n + 1][2] - 1 if n + 1 < len(starts) else len(lines))
            for n, (slug, title, start) in enumerate(starts)]


def section_text(raw, start, end):
    lines = raw.splitlines()[start - 1:end]
    footer = len(lines)
    for pos in range(len(lines) - 1, -1, -1):
        line = lines[pos]
        if not line.strip():
            continue
        if not re.fullmatch(r"\[\^[^\]]+\]:[ \t]+https?://\S+[ \t]*", line):
            break
        footer = pos
    if footer < len(lines):
        lines = lines[:footer]
        while lines and not lines[-1].strip():
            lines.pop()
    return "\n".join(lines), start + len(lines) - 1


def source_date(source):
    value = source.get("published_at") or source.get(PREFIX + "publication-date")
    if not value:
        return None
    raw = str(value)
    try:
        if len(raw) == 10:
            return date.fromisoformat(raw).isoformat()
        timestamp = datetime.fromisoformat(raw[:-1] + "+00:00" if raw.endswith("Z") else raw)
        if timestamp.tzinfo is not None:
            return timestamp.astimezone(timezone.utc).date().isoformat()
    except (ValueError, OverflowError):
        pass
    return None


def replace_note(db, head, path):
    raw = raw_note(head, path)
    meta, first = yaml_note(raw)
    if not meta.get("type"):
        return
    sources = meta.get("sources", [])
    d = {
        "path": path,
        "id": meta.get(PREFIX + "question-id") or meta.get("id") or path.removesuffix(".md"),
        "type": meta["type"],
        "status": meta.get("status", "stable"),
        "title": meta.get("title", Path(path).stem),
        "summary": str(meta.get("description") or meta.get("summary") or "")[:120],
        "as_of": meta.get("as_of_date") or meta.get(PREFIX + "cutoff-date"),
        "stale_after": meta.get("stale_after"),
        "mechanism_ref": meta.get("mechanism_ref"),
        "indeterminate_reason": meta.get("indeterminate_reason"),
        "superseded_by": meta.get("superseded_by"),
    }
    searchable = " ".join(map(str, (d["id"], d["title"], d["summary"], d["mechanism_ref"],
                                       meta.get("aliases"), meta.get("ticker"), meta.get("tags")))).lower()
    known_dates = [source_date(s) for s in sources]
    watermark = max(known_dates) if known_dates and all(known_dates) else None
    db.execute("INSERT INTO docs VALUES (?,?,?,?,?,?,?,?)",
               [path, d["id"], d["type"], d["status"], searchable, watermark,
                str(d["stale_after"])[:10] if d["stale_after"] else None, jsonline(d)])
    for link in sorted(set(re.findall(r"\]\(([^\s)#]+\.md)(?:#[^)]*)?\)", raw))):
        if ":" not in link:
            target = posixpath.normpath(link.lstrip("/") if link.startswith("/") else
                                       posixpath.join(posixpath.dirname(path), link))
            if target.split("/")[0] in SCOPES:
                db.execute("INSERT OR IGNORE INTO edges VALUES (?,?)", [path, target])
    for slug, title, start, end in section_bounds(raw, first):
        db.execute("INSERT INTO sections VALUES (?,?,?,?,?)", [path, slug, title, start, end])
    for src in sources:
        if "id" in src:
            db.execute("INSERT INTO sources VALUES (?,?,?)", [path, src["id"], jsonline(src)])


def prepare(db, head):
    db.execute("CREATE TABLE IF NOT EXISTS checkpoint(head VARCHAR)")
    db.execute("CREATE TABLE IF NOT EXISTS docs(path VARCHAR PRIMARY KEY,id VARCHAR,type VARCHAR,status VARCHAR,searchable VARCHAR,watermark DATE,stale DATE,metadata JSON)")
    db.execute("CREATE TABLE IF NOT EXISTS sections(path VARCHAR,slug VARCHAR,title VARCHAR,start_line INT,end_line INT,PRIMARY KEY(path,slug))")
    db.execute("CREATE TABLE IF NOT EXISTS sources(path VARCHAR,id VARCHAR,metadata JSON,PRIMARY KEY(path,id))")
    db.execute("CREATE TABLE IF NOT EXISTS edges(src VARCHAR,dst VARCHAR,PRIMARY KEY(src,dst))")
    previous = db.execute("SELECT head FROM checkpoint").fetchone()
    key = INDEX_RULES_VERSION + head
    if previous == (key,):
        return 0
    # Rebuild the disposable index when the interpretation of metadata changes.
    previous = previous[0].removeprefix(INDEX_RULES_VERSION) if (
        previous and previous[0].startswith(INDEX_RULES_VERSION)
    ) else None
    if previous:
        try:
            changed = scope(git("diff", "--name-only", "--no-renames", "-z",
                                previous, head, "--", *SCOPES).split("\0"))
            deleted = set(git("diff", "--diff-filter=D", "--name-only", "--no-renames", "-z",
                              previous, head, "--", *SCOPES).split("\0"))
        except subprocess.CalledProcessError:
            previous = None
    if not previous:
        for table in ("docs", "sections", "sources", "edges"):
            db.execute(f"DELETE FROM {table}")
        changed = scope(git("ls-tree", "-r", "--name-only", "-z", head, "--", *SCOPES).split("\0"))
        deleted = set()
    for path in sorted(changed):
        for table in ("docs", "sections", "sources", "edges"):
            db.execute(f"DELETE FROM {table} WHERE " + ("src=?" if table == "edges" else "path=?"), [path])
        if path not in deleted:
            replace_note(db, head, path)
    db.execute("DELETE FROM checkpoint")
    db.execute("INSERT INTO checkpoint VALUES (?)", [key])
    return len(changed)


def emit(head, rows, budget, total):
    selected = []
    for item in rows:
        result = {"commit": head, "items": selected + [item], "omitted": total - len(selected) - 1}
        if len(jsonline(result).encode()) + 1 > budget:
            break
        selected.append(item)
    print(jsonline({"commit": head, "items": selected, "omitted": total - len(selected)}))


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("action", choices=("map", "find", "open", "evidence", "related", "pack", "actions"))
    ap.add_argument("target", nargs="?")
    ap.add_argument("--doc")
    ap.add_argument("--hops", type=int, choices=(1,2), default=1)
    ap.add_argument("--ref")
    ap.add_argument("--as-of", type=date.fromisoformat)
    ap.add_argument("--type")
    ap.add_argument("--status", choices=("draft", "stable"))
    ap.add_argument("--budget", type=int, default=3072, metavar="UTF8_BYTES")
    ap.add_argument("--max-chars", type=int, default=3000)
    ap.add_argument("--limit", type=int, default=5, choices=range(1, 21))
    args = ap.parse_args()
    if not 256 <= args.budget <= 12288:
        ap.error("budget must be 256–12288 UTF-8 bytes")
    if args.action not in ("map", "actions") and not args.target:
        ap.error("find, open, evidence and pack require a target")
    if args.max_chars < 128:
        ap.error("max-chars must be at least 128")
    if args.action == "evidence" and not args.doc:
        ap.error("evidence requires --doc")
    if args.as_of and not args.ref:
        ap.error("historical lookup requires an explicit --ref")
    head = git("rev-parse", "--verify", "--end-of-options", f"{args.ref or 'HEAD'}^{{commit}}").strip()
    if args.as_of:
        stamp = int(git("show", "-s", "--format=%ct", head))
        if datetime.fromtimestamp(stamp, timezone.utc).date() >= args.as_of:
            ap.error("the Git snapshot is not earlier than --as-of (UTC day)")
    cache = ROOT / ".research-cache"
    cache.mkdir(exist_ok=True)
    filters = ["status <> 'deprecated'"]
    params = []
    if args.type:
        filters.append("type=?")
        params.append(args.type)
    if args.status:
        filters.append("status=?")
        params.append(args.status)
    if args.as_of:
        filters.append("watermark < ? AND (stale IS NULL OR stale > ?)")
        params.extend([args.as_of, args.as_of])
    eligible = " AND ".join(filters)
    dbfile = str(cache / "ctx-v3.duckdb")
    unchanged = False
    if Path(dbfile).exists():
        with duckdb.connect(dbfile, read_only=True) as probe:
            unchanged = probe.execute("SELECT head FROM checkpoint").fetchone() == (INDEX_RULES_VERSION + head,)
    with duckdb.connect(dbfile, read_only=unchanged) as db:
        changed = 0
        if not unchanged:
            db.execute("BEGIN")
            changed = prepare(db, head)
            db.execute("COMMIT")
        print(f"index: {changed} changed file(s)", file=sys.stderr)
        if args.action in ("map", "actions"):
            rows = [{"type": kind, "count": count} for kind, count in
                    db.execute(f"SELECT type, count(*) FROM docs WHERE {eligible} GROUP BY type ORDER BY type", params).fetchall()]
            if args.action == "actions":
                rows = db.execute(f"SELECT metadata FROM docs WHERE {eligible} ORDER BY CASE WHEN status='draft' THEN 0 ELSE 1 END, path LIMIT ?", params + [args.limit]).fetchall()
                rows = [{"next_lookup": json.loads(payload).get("title"), "path": json.loads(payload).get("path"), "status": json.loads(payload).get("status"), "summary": json.loads(payload).get("summary")} for (payload,) in rows]
            emit(head, rows, args.budget, len(rows))
        elif args.action == "find":
            query = args.target.strip()
            if not query:
                ap.error("empty query")
            rows = db.execute(f"""SELECT metadata, count(*) OVER() FROM docs
                WHERE {eligible} AND contains(searchable, ?)
                ORDER BY (id=?) DESC, path LIMIT ?""", params + [query.lower(), query, args.limit]).fetchall()
            emit(head, [json.loads(payload) for payload, _ in rows], args.budget, rows[0][1] if rows else 0)
        else:
            path, _, slug = (args.doc if args.action == "evidence" else args.target).partition("#")
            if args.action == "pack":
                try:
                    raw = raw_note(head, path)
                except subprocess.CalledProcessError:
                    ap.error("pack target must be a file path present in the selected Git snapshot")
                body = raw[:args.max_chars]
                emit(head, [{"path": path, "as_of": args.as_of.isoformat() if args.as_of else None,
                             "content": body, "truncated": len(raw) > args.max_chars}], args.budget, 1)
                return
            row = db.execute(f"SELECT metadata FROM docs WHERE {eligible} AND (id=? OR path=?)",
                             params + [path, path]).fetchall()
            if len(row) != 1:
                ap.error("no unique eligible document; use the exact path from find")
            doc = json.loads(row[0][0])
            if args.action == "related":
                rows = db.execute(f"""WITH RECURSIVE
                    eligible_docs AS (SELECT path, metadata FROM docs WHERE {eligible}),
                    adjacency AS (SELECT src, dst FROM edges UNION SELECT dst, src FROM edges),
                    walk(path, depth) AS (
                        SELECT ?::VARCHAR, 0
                        UNION
                        SELECT a.dst, w.depth + 1 FROM walk w JOIN adjacency a ON w.path=a.src
                        JOIN eligible_docs d ON d.path=a.dst WHERE w.depth < ?
                    ), closest AS (SELECT path, min(depth) AS hops FROM walk WHERE depth > 0 GROUP BY path)
                    SELECT d.metadata, c.hops, count(*) OVER() FROM closest c
                    JOIN eligible_docs d USING(path) WHERE c.path <> ?
                    ORDER BY c.hops, c.path LIMIT ?""",
                    params + [doc["path"], args.hops, doc["path"], args.limit]).fetchall()
                emit(head, [{"doc": json.loads(data), "hops": hops} for data, hops, _ in rows],
                     args.budget, rows[0][2] if rows else 0)
            elif args.action == "evidence":
                src = db.execute("SELECT metadata FROM sources WHERE path=? AND id=?", [doc["path"], args.target]).fetchone()
                emit(head, [{"doc": doc, "source": json.loads(src[0])}] if src else [], args.budget, int(bool(src)))
            else:
                sections = db.execute("SELECT slug,title,start_line,end_line FROM sections WHERE path=? ORDER BY start_line",
                                      [doc["path"]]).fetchall()
                if not slug:
                    rows = [{"doc": doc, "slug": key, "heading": title, "line": start}
                            for key, title, start, _ in sections]
                    emit(head, rows[:args.limit], args.budget, len(rows))
                else:
                    section = next((s for s in sections if s[0] == slug), None)
                    if not section:
                        ap.error("unknown heading; use open without # to list headings")
                    _, title, start, end = section
                    body, end = section_text(raw_note(head, doc["path"]), start, end)
                    ids = set(re.findall(r"\[\^([^\]]+)\]", body))
                    sources = [json.loads(payload) for key, payload in
                               db.execute("SELECT id,metadata FROM sources WHERE path=? ORDER BY id", [doc["path"]]).fetchall()
                               if not ids or key in ids]
                    emit(head, [{"doc": doc, "heading": title, "start": start, "end": end,
                                 "sources": sources, "content": body}], args.budget, 1)


if __name__ == "__main__":
    main()
