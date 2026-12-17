"""Derived local full-text index; no model or network calls."""
import argparse
import hashlib
import re
import posixpath
import sqlite3
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["index", "find", "get", "related"])
    parser.add_argument("query", nargs="?")
    args = parser.parse_args()
    with sqlite3.connect(ROOT / ".knowledge.sqlite") as db:
        db.execute("create table if not exists versions(path text primary key, digest text)")
        db.execute("create virtual table if not exists notes using fts5(path, body, tokenize='trigram')")
        db.execute("create table if not exists edges(source text, target text, primary key(source,target))")
        db.execute("create index if not exists edges_target on edges(target)")
        if args.action == "index":
            paths = subprocess.check_output(["git", "ls-files", "-z", "--", "*.md"], cwd=ROOT).decode().split("\0")
            previous = dict(db.execute("select path,digest from versions"))
            current = set()
            for name in filter(None, paths):
                path = ROOT / name
                if not path.is_file():
                    continue
                current.add(name)
                data = path.read_bytes()
                digest = hashlib.sha256(data).hexdigest()
                if previous.get(name) == "v2:" + digest:
                    continue
                db.execute("delete from edges where source=?", (name,))
                db.execute("delete from notes where path=?", (name,))
                db.execute("insert into notes values (?,?)", (name, data.decode("utf-8")))
                for link in re.findall(r"\]\(([^\s)#]+\.md)(?:#[^)]*)?\)", data.decode("utf-8")):
                    if ":" not in link and not link.startswith("/"):
                        target = posixpath.normpath(posixpath.join(posixpath.dirname(name), link))
                        db.execute("insert or ignore into edges values (?,?)", (name,target))
                db.execute("insert or replace into versions values (?,?)", (name,"v2:" + digest))
            for name in previous.keys() - current:
                db.execute("delete from notes where path=?", (name,))
                db.execute("delete from versions where path=?", (name,))
        elif args.action == "get":
            row = db.execute("select body from notes where path=?", (args.query,)).fetchone()
            if row is None:
                parser.error("unknown document; run index first")
            print(row[0])
        elif args.action == "related":
            for (path,) in db.execute("select target from edges where source=? union select source from edges where target=? order by 1 limit 50", (args.query,args.query)):
                print(path)
        else:
            if not args.query or len(args.query) < 3:
                parser.error("search requires at least three characters")
            phrase = '"' + args.query.replace('"', '""') + '"'
            for path, snippet in db.execute("select path, snippet(notes,1,'[',']','…',20) from notes where notes match ? order by rank,path limit 20", (phrase,)):
                print(path, snippet, sep=": ")

if __name__ == "__main__":
    main()
