"""Read-only Home decision history query."""
import argparse
import json
from pathlib import Path
from datetime import date
try:
    from .decision_history import _read_records
except ImportError:
    from decision_history import _read_records

def query(store, decision_id, as_of, watch_state=None):
    records=[r for r in _read_records(Path(store)) if r.get("decision_id")==decision_id and r.get("as_of","")<=as_of]
    if not records: return {"decision_id":decision_id,"status":"insufficient_evidence","message":"根拠不足: 該当する判断IDがありません。"}
    r=sorted(records,key=lambda x:(x.get("version",0),x.get("as_of","")))[-1]
    out={k:r.get(k) for k in ("decision_id","prior_judgment","new_judgment","reason","next_observation","as_of","source_url")}
    import re
    dates=re.findall(r"\d{4}-\d{2}-\d{2}"," ".join(str(v) for v in r.values()))
    deadlines=[d for d in dates if d>as_of]
    if deadlines: out["evaluation_status"]="未判定 / pending" if as_of<min(deadlines) else "期限到来"
    if watch_state:
        state=json.loads(Path(watch_state).read_text(encoding="utf-8")); out["watch_state"]=state
    return out

def main():
    p=argparse.ArgumentParser(); p.add_argument("--store",default="data/decision_history.jsonl"); p.add_argument("--decision-id",required=True); p.add_argument("--as-of",required=True); p.add_argument("--watch-state"); p.add_argument("--json",action="store_true"); a=p.parse_args(); date.fromisoformat(a.as_of)
    x=query(a.store,a.decision_id,a.as_of,a.watch_state)
    if a.json: print(json.dumps(x,ensure_ascii=False,indent=2))
    elif x.get("status"): print(x["message"])
    else:
        print(f"判断: {x['prior_judgment']} → {x['new_judgment']}\n決め手: {x['reason']}\n次の観測: {x['next_observation']}\n観測日: {x['as_of']}\n根拠URL: {x['source_url']}")
        if x.get("evaluation_status"): print(x["evaluation_status"])
        if a.watch_state: print("監視状態: "+json.dumps(x["watch_state"],ensure_ascii=False))
if __name__=="__main__": main()
