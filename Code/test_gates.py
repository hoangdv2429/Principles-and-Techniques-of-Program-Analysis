import tempfile, unittest, sys, subprocess, json
from pathlib import Path
from unittest.mock import patch
from gates import review, sample_mutants, markdown

class GatesTest(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.root=Path(self.tmp.name).resolve(); self.tests=self.root/'tests'; self.tests.mkdir(); (self.tests/'steps.py').write_text('context.table = []\n')
        self.cfg={'static_rules':['reserved_context_attribute'],'k':2,'mutant_pool':['a','b','c'],'baseline_command':['baseline'],'mutant_command':['mutant','{mutant}']}
    def tearDown(self): self.tmp.cleanup()
    def test_default_offline(self):
        with patch('gates.execute') as f:
            r=review(self.root,self.tests,self.cfg); f.assert_not_called(); self.assertEqual(len(r['static_findings']),1); self.assertEqual(r['mutation'],'not_run'); self.assertIn('manual oracle review',markdown(r))
    def test_sample(self):
        self.assertEqual(sample_mutants(['a','b','c'],2,1),sample_mutants(['c','b','a'],2,1))
        with self.assertRaises(ValueError): sample_mutants(['a','a'],2,1)
    def test_baseline_failure(self):
        with patch('gates.execute',return_value=('completed',1)) as f:
            r=review(self.root,self.tests,self.cfg,True); self.assertEqual(r['mutation'],'blocked_by_baseline'); self.assertEqual(f.call_count,1)
    def test_mutant_warning(self):
        with patch('gates.execute',side_effect=[('completed',0),('completed',10),('completed',0)]):
            r=review(self.root,self.tests,self.cfg,True); self.assertEqual(r['mutation'],'warning')
    def test_unknown(self):
        with patch('gates.execute',side_effect=[('completed',0),('completed',1),('unknown',None)]):
            r=review(self.root,self.tests,self.cfg,True); self.assertEqual(r['mutation'],'inconclusive')
    def test_no_warning(self):
        with patch('gates.execute',side_effect=[('completed',0),('completed',10),('completed',10)]):
            self.assertEqual(review(self.root,self.tests,self.cfg,True)['mutation'],'no_warning')
    def test_bad_config_fails_before_execution(self):
        self.cfg['mutant_pool']=['a','a']
        with patch('gates.execute') as f:
            with self.assertRaises(ValueError): review(self.root,self.tests,self.cfg,True)
            f.assert_not_called()
    def test_real_subprocess_protocol_synthetic(self):
        # Synthetic exit-code adapter only, not a real mutation engine.
        self.cfg.update(k=2,mutant_pool=['killed','survived'],
            baseline_command=[sys.executable,'-c','raise SystemExit(0)'],
            mutant_command=[sys.executable,'-c','import sys; raise SystemExit(10 if sys.argv[1]=="killed" else 0)','{mutant}'])
        r=review(self.root,self.tests,self.cfg,True)
        self.assertEqual(r['outcomes'],{'killed':'killed','survived':'survived'})
        self.assertEqual(r['mutation'],'warning')
    def test_cli_report_and_no_overwrite(self):
        cfg=self.root/'config.json'; cfg.write_text(json.dumps(self.cfg)); out=self.root/'review.md'
        args=[sys.executable,str(Path(__file__).with_name('gates.py')),'--project',str(self.root),'--tests',str(self.tests),'--config',str(cfg),'--out',str(out)]
        r=subprocess.run(args,capture_output=True,text=True); self.assertEqual(r.returncode,0,r.stderr)
        old=out.read_bytes(); self.assertIn(b'not_run',old)
        self.assertNotEqual(subprocess.run(args,capture_output=True).returncode,0); self.assertEqual(out.read_bytes(),old)
    def test_receipt_missing_is_unknown(self):
        self.cfg['project_revision']='demo-clean-v1'
        r=review(self.root,self.tests,self.cfg)
        doc={'schema':'gates-review-receipt/1','identity':r['identity'],'sample':r['planned_sample'],'baseline':'pass','outcomes':{r['planned_sample'][0]:'killed'}}
        with patch('gates.execute') as f:
            q=review(self.root,self.tests,self.cfg,receipt=doc); f.assert_not_called()
        self.assertEqual(q['mutation'],'inconclusive')
        self.assertEqual(q['outcomes'][r['planned_sample'][1]],'unknown')
    def test_receipt_rejects_changed_test(self):
        self.cfg['project_revision']='demo-clean-v1'
        r=review(self.root,self.tests,self.cfg)
        doc={'schema':'gates-review-receipt/1','identity':r['identity'],'sample':r['planned_sample'],'baseline':'pass','outcomes':{m:'killed' for m in r['planned_sample']}}
        (self.tests/'steps.py').write_text('context.table = [1]\n')
        with self.assertRaisesRegex(ValueError,'mismatch'): review(self.root,self.tests,self.cfg,receipt=doc)
    def test_receipt_rejects_nonpassing_baseline_with_outcomes(self):
        self.cfg['project_revision']='demo-clean-v1'
        r=review(self.root,self.tests,self.cfg)
        doc={'schema':'gates-review-receipt/1','identity':r['identity'],'sample':r['planned_sample'],'baseline':'fail','outcomes':{r['planned_sample'][0]:'killed'}}
        with self.assertRaises(ValueError): review(self.root,self.tests,self.cfg,receipt=doc)
    def test_framework_and_threshold(self):
        self.cfg.update(framework='behave',static_warning_count=2)
        (self.tests/'Steps.java').write_text('class Steps {}')
        q=review(self.root,self.tests,self.cfg)
        self.assertEqual(q['files'],1); self.assertEqual(q['static_status'],'no_warning')
        self.cfg.update(framework='cucumber')
        with self.assertRaises(ValueError): review(self.root,self.tests,self.cfg)
        self.cfg['static_rules']=[]
        q=review(self.root,self.tests,self.cfg); self.assertEqual(q['files'],1); self.assertEqual(q['static_status'],'not_configured')
    def test_receipt_cli_round_trip(self):
        self.cfg.update(project_revision='demo-clean-v1',framework='behave')
        cfg=self.root/'cfg.json'; cfg.write_text(json.dumps(self.cfg)); plan=self.root/'plan.json'; out=self.root/'review.md'
        args=[sys.executable,str(Path(__file__).with_name('gates.py')),'--project',str(self.root),'--tests',str(self.tests),'--config',str(cfg)]
        rr=subprocess.run(args+['--plan','--out',str(plan)],capture_output=True,text=True); self.assertEqual(rr.returncode,0,rr.stderr)
        doc=json.loads(plan.read_text()); doc.update(baseline='pass',outcomes={m:'killed' for m in doc['sample']}); plan.write_text(json.dumps(doc))
        rr=subprocess.run(args+['--receipt',str(plan),'--out',str(out)],capture_output=True,text=True); self.assertEqual(rr.returncode,0,rr.stderr)
        self.assertIn('G4 sample mutation: no_warning',out.read_text())
    def test_baseline_infrastructure_is_unknown(self):
        with patch('gates.execute',return_value=('completed',2)) as f:
            r=review(self.root,self.tests,self.cfg,True); self.assertEqual(r['baseline'],'unknown'); self.assertEqual(r['mutation'],'blocked_by_baseline'); self.assertEqual(f.call_count,1)
if __name__=='__main__': unittest.main()
