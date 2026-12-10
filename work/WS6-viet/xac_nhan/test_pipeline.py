"""Synthetic offline checks only; temporary files, never benchmark results."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import pipeline


class Checks(unittest.TestCase):
    def test_scores(self):
        pool=set(str(i) for i in range(15)); outside=set(str(i) for i in range(10,15))
        row={'passed':True,'mutation_status':'scored','kill_complete':False,'mutant_outcomes':{m:'failed' for m in pool}}
        row['mutant_outcomes']['0']='passed'
        self.assertEqual(pipeline.mutant_scores(row,pool,outside),(True,1.0))
        row['mutant_outcomes']['10']='passed'
        self.assertEqual(pipeline.mutant_scores(row,pool,outside),(False,.8))
        row['mutant_outcomes']['10']='timeout'
        with self.assertRaises(ValueError): pipeline.mutant_scores(row,pool,outside)
        del row['mutant_outcomes']['10']
        with self.assertRaises(ValueError): pipeline.mutant_scores(row,pool,outside)
        row={'passed':False,'mutation_status':'not_run','kill_complete':False,'mutant_outcomes':{}}
        self.assertEqual(pipeline.mutant_scores(row,pool,outside),(False,None))

    def test_frozen_and_paired_analysis(self):
        with tempfile.TemporaryDirectory() as d, patch.object(pipeline,'HERE',Path(d)):
            i='python-docx/a.feature:1'; ms=[str(n) for n in range(15)]
            (pipeline.HERE/'heldout.ids').write_text(i+'\n')
            p=pipeline.HERE/'effective_pools.jsonl'
            p.write_text(json.dumps({'instance_id':i,'mutant_ids':ms})+'\n')
            sm=sorted(ms,key=lambda m:hashlib.sha256(f'20261207|{i}|{m}'.encode()).hexdigest())[:10]
            s=pipeline.HERE/'mutant_sample.json'
            doc={'source_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'rows':[{'instance_id':i,'mutant_ids':sm,'pool_size':15}]}
            s.write_text(json.dumps(doc))
            pools,out=pipeline.frozen_pools([i])
            self.assertEqual(out[i],set(ms)-set(sm))
            # Both arms fail full KC; only gates kills all outside-sample mutants.
            rows=[]
            for arm in ('control','gates'):
                outcomes={m:'failed' for m in ms}
                outcomes[sorted(out[i])[0] if arm=='control' else sm[0]]='passed'
                rows.append({'instance_id':i,'arm':arm,'passed':True,'kill_complete':False,
                             'mutation_status':'scored','infrastructure_excluded':False,'mutant_outcomes':outcomes})
            f=pipeline.HERE/'final_rows.jsonl'
            f.write_text(''.join(json.dumps(r)+'\n' for r in rows))
            pipeline.analyze(f)
            result=json.loads((pipeline.HERE/'analysis.json').read_text())
            self.assertEqual(result['delta_KC_outside_sample'],1.0)
            self.assertEqual(result['delta_KC_full_descriptive'],0.0)
            self.assertEqual(result['p_two_sided'],1.0)
            self.assertEqual(result['arms']['gates']['KC_outside_sample'],1)
            f.write_text(json.dumps(rows[0])+'\n')
            with self.assertRaises(ValueError): pipeline.analyze(f)
            doc['rows'][0]['mutant_ids'].reverse(); s.write_text(json.dumps(doc))
            with self.assertRaises(ValueError): pipeline.frozen_pools([i])


if __name__=='__main__':
    unittest.main()
