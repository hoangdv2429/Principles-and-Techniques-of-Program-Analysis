"""Đọc kết quả chấm có sẵn trong repo. Chỉ dùng thư viện chuẩn của Python 3."""
import collections
import glob
import json
import os
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))

RUNS = {  # nhãn -> (thư mục thí nghiệm, tiền tố tên run)
    "A1": ("E1", "E1-A-"), "A2": ("E1r2", "E1r2-A-"),
    "B1": ("E1", "E1-B-"), "B2": ("E1r2", "E1r2-B-"),
    "A+pilot": ("Aplus", "Aplus-"), "A+1": ("Aplus2", "Aplus2-"), "A+2": ("Aplus2r2", "Aplus2r2-"),
    "E2": ("E2", "E2-"), "E2ctrl": ("E2ctrl", "E2ctrl-"),
}


def runs(label):
    """instance_id -> bản ghi instances.jsonl (kèm thư mục run)."""
    exp, prefix = RUNS[label]
    out = {}
    for d in sorted(glob.glob(f"{ROOT}/results/{exp}/runs/{prefix}*/*/th")):
        for line in open(d + "/instances.jsonl"):
            r = json.loads(line)
            r["_dir"] = d
            out[r["instance_id"]] = r
    return out


def _jsonl_by(path, key, value):
    for line in open(path):
        p = json.loads(line)
        if p.get(key) == value:
            return p
    return None


def produced(r):
    """Danh sách file test agent nộp: [{'file_path', 'code'}]."""
    p = _jsonl_by(r["_dir"] + "/predictions.norm.jsonl", "instance_id", r["instance_id"])
    return p["produced_files"] if p else []


def code(r):
    return "\n".join(f.get("code", "") for f in produced(r))


def exec_record(r):
    return _jsonl_by(r["_dir"] + "/exec.jsonl", "item_id", r["instance_id"]) or {}


def first_failure(r):
    """(câu step, thông báo lỗi) của step trượt đầu tiên."""
    for s in exec_record(r).get("per_step", []):
        if s.get("result") == "failed":
            return (s.get("text") or "", (s.get("error") or "").replace("\n", " "))
    return ("", "")


def mutants(r):
    """mutant_id -> outcome ('failed' = bị diệt, 'passed' = sống)."""
    res = {}
    for f in glob.glob(r["_dir"] + "/mutation/w*.jsonl") + glob.glob(r["_dir"] + "/w*.jsonl"):
        for line in open(f):
            m = json.loads(line)
            if m["instance_id"] == r["instance_id"]:
                res[m["mutant_id"]] = m["outcome"]
    return res


_MAN = {}


def manifest(project):
    """mutant_id -> mô tả mutant (file, dòng, operator, original, mutated)."""
    if project not in _MAN:
        f = sorted(glob.glob(f"{ROOT}/results/E1/runs/E1-A-{project}-c01/*/th/cache/manifest.json"))[0]
        _MAN[project] = {m["id"]: m for m in json.load(open(f))["mutants"]}
    return _MAN[project]


def state(r):
    return "KC" if r["kill_complete"] else ("P" if r["passed"] else "F")


def opens_fixture(src):
    """Test python-docx mở tài liệu mẫu: Document(<đối số>) thay vì Document()."""
    return bool(re.search(r"Document\(\s*[^)\s]", src))


def fisher(a, b, c, d):
    """Kiểm định chính xác Fisher hai phía cho bảng [[a, b], [c, d]]."""
    from math import comb
    n, r1, c1 = a + b + c + d, a + b, a + c
    p = lambda x: comb(r1, x) * comb(n - r1, c1 - x) / comb(n, c1)
    p0 = p(a)
    return sum(p(x) for x in range(max(0, c1 - (n - r1)), min(r1, c1) + 1) if p(x) <= p0 + 1e-12)


def short(iid):
    return iid.split("features/")[-1]
