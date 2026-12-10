"""Offline regression for archive refresh across a BA halt rename."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
import log_archive as a

class ArchiveRename(unittest.TestCase):
    def test_rename_and_restore(self):
        with tempfile.TemporaryDirectory() as d:
            here=Path(d)
            logs=here/"logs"
            feat=logs/"ba"/"feature"
            feat.mkdir(parents=True)
            (here/"runs").mkdir()
            halt=feat/"halt.json"
            halt.write_bytes(b'{"reason":"capacity"}\n')
            stable=feat/"attempts.jsonl"
            stable.write_bytes(b'{"event":"end"}\n')
            with patch.object(a,"HERE",here),patch.object(a,"LOGS",logs):
                a.refresh()
                target=feat/"halt.infrastructure-resumed-123.json"
                halt.rename(target)
                a.refresh()
                rows=a.load_manifest()
                a.verify(rows)
                self.assertNotIn("ba/feature/halt.json",{r["path"] for r in rows})
                self.assertIn("ba/feature/"+target.name,{r["path"] for r in rows})
                target.unlink()
                a.restore()
                self.assertFalse(halt.exists())
                self.assertEqual(target.read_bytes(),b'{"reason":"capacity"}\n')
                stable.unlink()
                with self.assertRaisesRegex(RuntimeError,"without verified rename"):
                    a.refresh()
    def test_wrong_bytes_or_feature_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"renamed"
            p.write_bytes(b"wrong")
            old=[dict(path="ba/feature/halt.json",bytes=3,sha256=a.sha(b"old"))]
            with self.assertRaises(RuntimeError):
                a.reconcile_missing(old,[("ba/feature/halt.quota-resumed-123.json",p)])
            p.write_bytes(b"old")
            with self.assertRaises(RuntimeError):
                a.reconcile_missing(old,[("ba/other/halt.quota-resumed-123.json",p)])
if __name__=="__main__": unittest.main()
