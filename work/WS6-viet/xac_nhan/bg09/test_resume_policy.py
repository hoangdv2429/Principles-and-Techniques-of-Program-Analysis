"""Offline checks for quota policy and the exact owner decision."""
import unittest
from unittest.mock import patch
from datetime import datetime, timezone
import operations as op
from effective_schedule import schedule, EXCLUDED, active_features, FEATURE

class Policy(unittest.TestCase):
    def test_owner_scope(self):
        batches = schedule()
        self.assertEqual([len(b['instances']) for b in batches],[5,5,5,5,4,5,4,5])
        self.assertEqual(sum(len(b['instances']) for b in batches),38)
        self.assertFalse(set(EXCLUDED)&{i for b in batches for i in b['instances']})
        self.assertEqual(active_features([{'key':FEATURE},{'key':'other'}]),[{'key':'other'}])
    def snapshot(self,p=90,s=97):
        return {'rate_limits':{'primary':{'used_percent':p,'resets_at':2000},
                               'secondary':{'used_percent':s,'resets_at':3000}}}
    def test_natural_wait_both_windows(self):
        with patch.object(op.time,'time',return_value=1000):
            self.assertEqual(op.natural_wait_until(self.snapshot()),3120)
            self.assertIsNone(op.natural_wait_until(self.snapshot(89,96)))
    def test_expired_snapshot_no_proactive_wait(self):
        with patch.object(op.time,'time',return_value=4000):
            self.assertIsNone(op.natural_wait_until(self.snapshot()))
    def test_actual_quota_failure_can_resume_after_known_elapsed_window(self):
        t=datetime.fromtimestamp(1500,timezone.utc).isoformat()
        with patch.object(op.time,'time',return_value=4000):
            self.assertEqual(op.quota_failure_resume_at(self.snapshot(),t),3120)
    def test_no_stale_or_unknown_retry(self):
        t=datetime.fromtimestamp(4000,timezone.utc).isoformat()
        self.assertIsNone(op.quota_failure_resume_at(self.snapshot(),t))
        self.assertIsNone(op.quota_failure_resume_at(None,t))
        self.assertIsNone(op.quota_failure_resume_at(self.snapshot(),None))
if __name__=='__main__':unittest.main()
