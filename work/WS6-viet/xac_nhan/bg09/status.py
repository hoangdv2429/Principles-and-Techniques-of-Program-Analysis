"""Recount operational progress from raw ledgers; never infer experiment scores."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    features = []
    for p in sorted((HERE/'logs/ba').glob('*/attempts.jsonl')):
        rr = [json.loads(l) for l in p.read_text().splitlines()]
        features.append(dict(key=p.parent.name,started=sum(r['event']=='start' for r in rr),
            ended=sum(r['event']=='end' for r in rr),completed_stages=[s for s in ('brd','srs','basic','detail') if (p.parent/(s+'.ok')).exists()],
            halted=json.loads((p.parent/'halt.json').read_text()) if (p.parent/'halt.json').exists() else None,
            ledger_sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    result = dict(timestamp=datetime.now(timezone.utc).isoformat(),features=features,
                  ba_calls_started=sum(f['started'] for f in features),ba_calls_ended=sum(f['ended'] for f in features),
                  initial_predictions=sum(len(p.read_text().splitlines()) for p in (HERE/'predictions/initial').rglob('predictions.jsonl')),
                  note='Operational counts only; no final rows or KC estimates.')
    (HERE/'receipts/status.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))


if __name__=='__main__':
    main()
