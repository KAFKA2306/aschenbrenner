"""Derived local full-text index; no model or network calls."""
import argparse
import hashlib
import sqlite3
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("action", choices=["index", "find"])
    parser.add_argument("query", nargs="?")
    args = parser.parse_args()
    with sqlite3.connect(ROOT / ".knowledge.sqlite") as db:
        db.execute("create table if not exists versions(path text primary key, digest text)")
        db.execute("create virtual table if not exists notes using fts5(path, body, tokenize='trigram')")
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
                if previous.get(name) == digest:
                    continue
                db.execute("delete from notes where path=?", (name,))
                db.execute("insert into notes values (?,?)", (name, data.decode("utf-8")))
                db.execute("insert or replace into versions values (?,?)", (name,digest))
            for name in previous.keys() - current:
                db.execute("delete from notes where path=?", (name,))
                db.execute("delete from versions where path=?", (name,))
        else:
            if not args.query or len(args.query) < 3:
                parser.error("search requires at least three characters")
            phrase = '"' + args.query.replace('"', '""') + '"'
            for path, snippet in db.execute("select path, snippet(notes,1,'[',']','…',20) from notes where notes match ? order by rank,path limit 20", (phrase,)):
                print(path, snippet, sep=": ")

if __name__ == "__main__":
    main()
