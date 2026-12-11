"""Guard the actual receipt contract and exclusion of incomplete mutation evidence."""
import copy
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import machine_flow as m


class Receipts(unittest.TestCase):
    def test_real_b01_no_duplicate_or_initial_rerun(self):
        batch=json.loads((m.FROZEN/'schedule.json').read_text())[0]
        original=m.receipt
        with patch.object(m,'receipt',side_effect=lambda r:original(r) if r['stage']=='g2' else None):
            action,requests,status=m.advance(batch)
        self.assertIsNone(action)
        self.assertEqual(status,'waiting_G4')
        self.assertEqual(len(requests),2)
        self.assertEqual(m.rows(m.ROOT/json.loads(requests[0].read_text())['predictions']['path']),
                         m.rows(m.ROOT/json.loads(requests[1].read_text())['predictions']['path']))

    def sample_receipt(self,change=None):
        request=json.loads((m.HERE/'requests/python-docx-b01-g4.json').read_text())
        mids=request['sampled_mutant_ids']
        receipt={'run_id':request['run_id'],'rc':0,'sha256':{
            'predictions':request['predictions']['sha256'],'instances':request['ids']['sha256'],'sample':request['sample']['sha256']},
            'instances':[{'instance_id':i,'status':'complete','warning':False,'dropped':0,'missing':0,
                          'pairs':[{'mutant_id':mid,'outcome':'failed','verdict':'kill'} for mid in ids]} for i,ids in mids.items()]}
        if change:change(receipt)
        with tempfile.TemporaryDirectory(dir=m.HERE/'runs/tmp') as d:
            here=Path(d);p=here/'receipts/main-machine/test/receipt_g4.json';p.parent.mkdir(parents=True);p.write_text(json.dumps(receipt))
            with patch.object(m,'HERE',here):return m.receipt(request)

    def test_complete_exact_sample(self):self.assertIsNotNone(self.sample_receipt())
    def test_dropped_is_unknown(self):
        self.assertIsNone(self.sample_receipt(lambda r:r['instances'][0]['pairs'][0].update(verdict='dropped')))
    def test_survivor_needs_warning(self):
        with self.assertRaisesRegex(RuntimeError,'warning mismatch'):
            self.sample_receipt(lambda r:r['instances'][0]['pairs'][0].update(outcome='passed',verdict='survived'))
    def test_different_sample_blocked(self):
        with self.assertRaisesRegex(RuntimeError,'frozen S_i'):
            self.sample_receipt(lambda r:r['instances'][0]['pairs'][0].update(mutant_id='NOT_IN_SAMPLE'))
    def test_candidate_hash_blocked(self):
        with self.assertRaisesRegex(RuntimeError,'hash mismatch'):
            self.sample_receipt(lambda r:r['sha256'].update(predictions='0'*64))


if __name__=='__main__':unittest.main()
