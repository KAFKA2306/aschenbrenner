"""Deterministic source checkpoint and notification runner."""
import argparse
import json
import sys
from pathlib import Path

try:
    from .source_watch import check
except ImportError:
    from source_watch import check


def run(state_dir, source, source_id, run_key, as_of, simulate_crash=False):
    root = Path(state_dir)
    root.mkdir(parents=True, exist_ok=True)
    watch = check(source, root / "source-state.json")
    cp_path, note_path = root / "checkpoints.json", root / "notifications.jsonl"
    checkpoints = json.loads(cp_path.read_text(encoding="utf-8")) if cp_path.exists() else {}
    notes = note_path.read_text(encoding="utf-8").splitlines() if note_path.exists() else []
    if run_key in checkpoints:
        if not any(json.loads(line).get("run_key") == run_key for line in notes):
            item = checkpoints[run_key]
            with note_path.open("a", encoding="utf-8") as f:
                f.write(json.dumps({"run_key":run_key,"source_id":source_id,"sha256":item["sha256"],"as_of":item["as_of"]})+"\n")
            notes.append("resume")
        return {"status": watch["status"], "decision_count": len(checkpoints), "notification_count": len(notes), "model_calls": 0, "resumed": True}
    if watch["status"] == "unchanged":
        return {"status": "unchanged", "decision_count": len(checkpoints), "notification_count": len(notes), "model_calls": 0}
    if watch["status"] == "fetch_failed":
        fail = root / "failures.jsonl"
        with fail.open("a", encoding="utf-8") as handle:
            handle.write(json.dumps({"run_key":run_key,"source_id":source_id,"as_of":as_of,"status":"fetch_failed"})+"\n")
        return {"status":"fetch_failed","decision_count":len(checkpoints),"notification_count":len(notes),"model_calls":0}
    checkpoints[run_key] = {"source_id":source_id,"sha256":watch["sha256"],"as_of":as_of}
    cp_path.write_text(json.dumps(checkpoints, ensure_ascii=False, sort_keys=True, indent=2)+"\n", encoding="utf-8")
    if simulate_crash:
        raise RuntimeError("simulated crash after checkpoint save")
    with note_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"run_key":run_key,"source_id":source_id,"sha256":watch["sha256"],"as_of":as_of})+"\n")
    return {"status":watch["status"],"decision_count":len(checkpoints),"notification_count":len(notes)+1,"model_calls":0}


def main(argv=None):
    p=argparse.ArgumentParser(); p.add_argument("--state-dir",required=True); p.add_argument("--source",required=True); p.add_argument("--source-id",required=True); p.add_argument("--run-key",required=True); p.add_argument("--as-of",required=True); p.add_argument("--simulate-crash-after-save",action="store_true"); a=p.parse_args(argv)
    try: print(json.dumps(run(a.state_dir,a.source,a.source_id,a.run_key,a.as_of,a.simulate_crash_after_save),ensure_ascii=False)); return 0
    except RuntimeError as e: print(str(e),file=sys.stderr); return 2
if __name__ == "__main__": sys.exit(main())
