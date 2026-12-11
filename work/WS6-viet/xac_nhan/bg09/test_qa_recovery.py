"""No-model regression for exact QA-first recovery, pass and reject branches."""
import unittest
from types import SimpleNamespace
from qa_recovery import pending_qa_loop, validate_native_status

class Draft:
    def __init__(self,label): self.label=label
    def model_dump(self,**kw): return {'draft':self.label}

class Recovery(unittest.TestCase):
    def simulate(self, reject=False, empty=False, wrong_draft=False):
        team=SimpleNamespace(rounds=1,max_rounds=3)
        d=Draft('call03')
        seen=[]
        def writer(previous,feedback):
            seen.append(('writer',list(feedback)))
            return SimpleNamespace(value=Draft('corrected-round3'))
        def reviewer(draft):
            seen.append(('qa',draft.label))
            return reject
        def native(t,**kw):
            t.rounds+=1
            out=kw['write'](kw['start'],kw['start_feedback'])
            self.assertEqual(out.input_tokens+out.output_tokens,0)
            kw['gate'](out.value)
            rejected=kw['review'](Draft('wrong') if wrong_draft else out.value)
            if rejected:
                t.rounds+=1
                next=kw['write'](out.value,[] if empty else ['actual QA2 blocker'])
                kw['review'](next.value)
            return out.value
        pending_qa_loop(native,team,write=writer,review=reviewer,gate=lambda d:[],start=d,start_feedback=[])
        return seen
    def test_pass_qa2_no_writer(self):
        self.assertEqual(self.simulate(),[('qa','call03')])
    def test_reject_qa2_writer_uses_reasons(self):
        self.assertEqual(self.simulate(reject=True),[('qa','call03'),('writer',['actual QA2 blocker']),('qa','corrected-round3')])
    def test_empty_feedback_blocks_writer(self):
        with self.assertRaisesRegex(RuntimeError,'nonempty reasons'):
            self.simulate(reject=True,empty=True)
    def test_wrong_draft_blocks_qa(self):
        with self.assertRaisesRegex(RuntimeError,'exact call03 draft'):
            self.simulate(wrong_draft=True)
class NativeStatus(unittest.TestCase):
    def test_clean(self):
        validate_native_status('',feature_root=True)
    def test_local_templates(self):
        validate_native_status('?? templates/',feature_root=True)
    def test_other_untracked(self):
        with self.assertRaisesRegex(RuntimeError,'unexpected changes'):
            validate_native_status('?? templates/\n?? projects/PRJ-001/other.json',feature_root=True)
    def test_tracked_or_staged(self):
        for status in (' M projects/PRJ-001/project.json','M  templates/brd.xlsx','A  templates/new.xlsx'):
            with self.subTest(status=status),self.assertRaisesRegex(RuntimeError,'unexpected changes'):
                validate_native_status(status,feature_root=True)
    def test_wrong_root(self):
        with self.assertRaisesRegex(RuntimeError,'unexpected changes'):
            validate_native_status('?? templates/',feature_root=False)
if __name__=='__main__':unittest.main()
