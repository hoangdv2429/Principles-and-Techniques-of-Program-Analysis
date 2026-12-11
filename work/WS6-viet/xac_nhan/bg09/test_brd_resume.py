"""Offline regression for STOP-interrupted BRD and immutable intake reuse."""
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from run_feature import reuse_intake, stopped_brd_args

class Resume(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root=Path(self.tmp.name)
        self.project=root/'project'
        self.logs=root/'logs'/'ba'/'feature'
        self.logs.mkdir(parents=True)
        self.source=root/'f.md'
        self.source.write_bytes(b'frozen requirement\n')
        self.digest=hashlib.sha256(self.source.read_bytes()).hexdigest()
        self.stored=self.project/'intake'/'f.md'
        self.stored.parent.mkdir(parents=True)
        self.ledger=self.logs/'attempts.jsonl'
        self.ledger.write_text(''.join(json.dumps(dict(event=e,attempt=i,stage='brd'))+'\n' for i in range(1,4) for e in ('start','end')))
        (self.logs/'01-brd.receipt.json').write_text('{}')
        (self.logs/'01-brd.log').write_text('RuntimeError: Operator STOP checkpoint; no further model calls\n')
        (self.logs.parent.parent/'llm_calls.tsv').write_text('label\ttool\nfeature/brd\tsubmit_brd\nfeature/brd\tsubmit_qa_report\nfeature/brd\tsubmit_brd\n')
    def test_fresh_intake_no_flag(self):
        self.assertEqual(reuse_intake(self.project,self.source,self.digest),[])
    def test_identical_intake(self):
        self.stored.write_bytes(self.source.read_bytes())
        self.assertEqual(reuse_intake(self.project,self.source,self.digest),['--reuse-intake'])
    def test_changed_intake_blocked(self):
        self.stored.write_bytes(b'changed')
        with self.assertRaisesRegex(RuntimeError,'differs'):
            reuse_intake(self.project,self.source,self.digest)
    def test_stop_no_native_checkpoint(self):
        with self.assertRaisesRegex(RuntimeError,'No validated BRD checkpoint'):
            stopped_brd_args(self.project,self.logs,self.ledger,'feature')
    def test_stop_native_checkpoint(self):
        p=self.project/'runs'/'RUN-0001'/'checkpoint.json'
        p.parent.mkdir(parents=True)
        p.write_text(json.dumps(dict(stage='BRD',round=2)))
        with self.assertRaisesRegex(RuntimeError,'Unrecognized orphan checkpoint'):
            stopped_brd_args(self.project,self.logs,self.ledger,'feature')
        (p.parent/'team-summary.json').write_text('{}')
        self.assertEqual(stopped_brd_args(self.project,self.logs,self.ledger,'feature'),['--resume','RUN-0001','--rounds','1'])
    def test_unrelated_failure_blocked(self):
        (self.logs/'01-brd.log').write_text('unexpected error')
        with self.assertRaisesRegex(RuntimeError,'STOP history'):
            stopped_brd_args(self.project,self.logs,self.ledger,'feature')
if __name__=='__main__':unittest.main()
