"""Offline regression for same-round native QA-only continuation."""
import unittest
from types import SimpleNamespace
from unittest.mock import patch
import detail_qa_resume as d

class Draft:
    def __init__(self, value): self.value=value
    def model_dump(self, **kw): return self.value

class DetailQA(unittest.TestCase):
    def test_same_round_pass(self):
        import masterba.team.design_test_loop as native
        team=SimpleNamespace(run_id='RUN-0004',rounds=1,max_rounds=1+d.NATIVE_RESUME_ROUNDS)
        design,tests=Draft({'design':1}),Draft({'tests':1})
        cp={'round':1,'drafts':{'design':design.value,'tests':tests.value}}
        start=SimpleNamespace(design=design,tests=tests,to_designer=(),to_tester=())
        loop=SimpleNamespace(design=design,tests=tests,unresolved=[],_review=lambda:None)
        with patch.object(native,'_Loop',return_value=loop) as ctor:
            result=d.qa_only(team,object(),start,cp,'RUN-0004')
        ctor.assert_called_once()
        self.assertIs(result.design,design)
        self.assertIs(result.tests,tests)
        self.assertEqual(team.rounds,1)
    def test_wrong_round_rejected(self):
        with self.assertRaisesRegex(RuntimeError,'Unexpected native resumed round'):
            d.qa_only(SimpleNamespace(run_id='RUN-0004',rounds=2,max_rounds=3),None,None,{'round':1},'RUN-0004')
    def test_wrong_max_rounds_rejected(self):
        with self.assertRaisesRegex(RuntimeError,'Unexpected native resumed round'):
            d.qa_only(SimpleNamespace(run_id='RUN-0004',rounds=1,max_rounds=2),None,None,{'round':1},'RUN-0004')
    def test_call_limit(self):
        self.assertEqual(d.NATIVE_RESUME_ROUNDS,2)
        self.assertFalse(d.authorized_qa([], 'submit_qa_report'))
if __name__=='__main__':unittest.main()
