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
class BaselineRestore(unittest.TestCase):
    def test_restore_without_overwrite_and_partial_newer_block(self):
        import hashlib
        import json
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            here=root/"work/WS6-viet/xac_nhan/bg09"
            logs=here/"logs"
            logs.mkdir(parents=True)
            (here/"receipts").mkdir()
            payloads={"logs/manifest.jsonl":b"manifest",**{"logs/"+g+"_logs.zip":g.encode() for g in a.GROUPS},
                      "predictions/jobs/j/workspaces/0000.log":b"workspace"}
            def blob(data):
                return hashlib.sha1(b"blob "+str(len(data)).encode()+b"\0"+data).hexdigest()
            idx={"schema":"bg09-local-log-baseline/1","source_commit":"a"*40,
                 "files":[{"path":n,"bytes":len(b),"git_blob_sha":blob(b)} for n,b in payloads.items()]}
            (here/"receipts/log_archive_baseline.json").write_text(json.dumps(idx))
            def show(args,**kw):
                name=args[-1].split(":",1)[1]
                return payloads[str(Path(name).relative_to(a.REL))]
            with patch.object(a,"HERE",here),patch.object(a,"LOGS",logs),patch.object(a,"ROOT",root),patch.object(a.subprocess,"check_output",side_effect=show):
                self.assertEqual(a.restore_baseline(),5)
                self.assertEqual(a.restore_baseline(),0)
                (logs/"manifest.jsonl").write_bytes(b"newer")
                self.assertEqual(a.restore_baseline(),0)
                (logs/"ba_logs.zip").unlink()
                with self.assertRaisesRegex(RuntimeError,"newer data"):
                    a.restore_baseline()
if __name__=="__main__": unittest.main()
