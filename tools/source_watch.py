"""Fetch and version source content; never invokes an analysis model."""
import argparse, hashlib, json, sys, urllib.request
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote, urlparse

def fetch(source):
    parsed = urlparse(source)
    if parsed.scheme == "file": return Path(unquote(parsed.path)).read_bytes(), 200
    if not parsed.scheme: return Path(source).read_bytes(), 200
    req = urllib.request.Request(source, headers={"User-Agent": "aschenbrenner-source-watch/1.0"})
    with urllib.request.urlopen(req, timeout=30) as response: return response.read(), response.status

def check(source, state_path):
    state_path = Path(state_path)
    state = json.loads(state_path.read_text(encoding="utf-8")) if state_path.exists() else {"sources": {}}
    previous = state["sources"].get(source, [])
    last = previous[-1] if previous else None
    now = datetime.now(timezone.utc).isoformat()
    try:
        raw, status = fetch(source)
        normalized = "\n".join(line.rstrip() for line in raw.decode("utf-8", errors="replace").replace("\r\n", "\n").replace("\r", "\n").splitlines()).strip() + "\n"
        digest = hashlib.sha256(normalized.encode()).hexdigest()
        if last and last["sha256"] == digest: result = {"status":"unchanged", "should_analyze":False, "sha256":digest, "http_status":status}
        else:
            record = {"sha256":digest, "retrieved_at":now, "http_status":status, "version_id":digest[:16], "previous_sha256":last["sha256"] if last else None}
            state["sources"].setdefault(source, []).append(record)
            state_path.parent.mkdir(parents=True, exist_ok=True)
            state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
            result = {"status":"new" if last is None else "revised", "should_analyze":True, **record}
    except Exception as exc:
        result = {"status":"fetch_failed", "should_analyze":False, "error":f"{type(exc).__name__}: {exc}", "last_success_at":last.get("retrieved_at") if last else None, "previous_sha256":last.get("sha256") if last else None}
    return {**result, "source":source, "checked_at":now, "model_calls":0}

def main():
    parser=argparse.ArgumentParser(description=__doc__); parser.add_argument("source"); parser.add_argument("--state",required=True); args=parser.parse_args()
    result=check(args.source,args.state); print(json.dumps(result,ensure_ascii=False)); return 1 if result["status"]=="fetch_failed" else 0
if __name__ == "__main__": sys.exit(main())
PY
