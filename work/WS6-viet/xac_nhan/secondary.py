"""Descriptive G4 measures on pre-repair candidates; unknowns stay explicit.
Input JSONL: iid/arm, full_KC (bool|null), sample_outcomes (list of str),
contract_false_alarm (bool|null), duyet_boi. Contract labels are human-approved.
"""
import json
import sys
from collections import defaultdict
from pathlib import Path

def main(src):
    data=[json.loads(l) for l in Path(src).read_text().splitlines() if l.strip()]
    out={}; seen=set(); groups=defaultdict(list)
    allowed=set((Path(__file__).parent/'heldout.ids').read_text().splitlines())
    for r in data:
        key=r['instance_id'],r['arm']
        if key in seen or key[0] not in allowed or key[1] not in ('control','gates'): raise ValueError('invalid/duplicate key')
        seen.add(key); groups[key[1]].append(r)
    for arm,rs in groups.items():
        warnings=good=fp=bad=hit=unknown=reviewed=false=0
        for r in rs:
            ms=r['sample_outcomes']; warn='passed' in ms; complete=bool(ms) and all(v in ('passed','failed') for v in ms)
            warnings+=warn
            if not complete or type(r.get('full_KC')) is not bool: unknown+=1; continue
            if r['full_KC']: good+=1; fp+=warn
            else: bad+=1; hit+=warn
            if warn and r.get('duyet_boi') and type(r.get('contract_false_alarm')) is bool:
                reviewed+=1; false+=r['contract_false_alarm']
        out[arm]={'rows':len(rs),'warnings':warnings,'sample_or_reference_unknown':unknown,
                  'FPR_benchmark':{'numerator':fp,'denominator':good,'rate':fp/good if good else None},
                  'sensitivity':{'numerator':hit,'denominator':bad,'rate':hit/bad if bad else None},
                  'FDR_contract':{'numerator':false,'denominator':reviewed,'rate':false/reviewed if reviewed else None},
                  'warnings_not_reviewed':warnings-reviewed}
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__': main(sys.argv[1])
