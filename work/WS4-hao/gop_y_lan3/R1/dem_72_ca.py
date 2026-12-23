"""Góp ý lần 3, nhóm R1: trong 72 lượt trượt RQ1 xếp vào khâu nối/gọi API, bao nhiêu lượt
chưa tới phép kiểm và bao nhiêu lượt đã tới phép kiểm nhưng vẫn hỏng do lỗi nối hoặc gọi trước.

Chạy từ gốc repo:  python3 -I -B work/WS4-hao/gop_y_lan3/R1/dem_72_ca.py

Đầu vào (chỉ đọc):
  - work/WS2-hien/fail_causes.csv: 73 lượt trượt chính thức (E1 hai lượt, A+ pilot, A+ mẫu vừa), nhãn đã duyệt;
    lấy 72 dòng `goi_sai_api`.
  - results/{E1,E1r2,Aplus,Aplus2}/runs/*/<project>/th/exec.jsonl: `per_step` (bước trượt đầu tiên, lỗi) và
    `stdout_tail` (log behave/cucumber); `bench_meta.n_oracle_steps` để đối chiếu.
  - task gốc (results/E1/inputs, results/Aplus, results/Aplus2/inputs): Gherkin của kịch bản và Background,
    để biết bước trượt là Given, When hay Then.
  Không đọc results/E2*.

Cách xếp (theo bước trượt đầu tiên, như fail_causes.md mục 3):
  - "bước kiểm" là bước Then (And/But sau Then tính là Then).
  - chưa tới bước kiểm: bước trượt đầu tiên là Given/When.
  - tới bước Then nhưng phép so chưa chạy: bước trượt là Then, lỗi là exception khác assertion
    (ví dụ `'NoneType' object has no attribute ...` khi đọc `context.table`), tức đổ trước khi so.
  - đã tới phép kiểm: bước trượt là Then và lỗi là assertion (Python `assert`, behave in "ASSERT FAILED",
    Java `AssertionFailedError`/`AssertionError`): phép so đã chạy và trượt.
Chỉ đếm, mô tả. Không kiểm định.
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
CSV = os.path.join(ROOT, "work", "WS2-hien", "fail_causes.csv")

# (thi_nghiem, luot, nhanh) -> (thư mục results, tiền tố run) — như SPECS của work/WS2-hien/fail_causes.py
RUNS = {
    ("E1", "1", "A"): ("E1", "E1-A-"),
    ("E1", "1", "B"): ("E1", "E1-B-"),
    ("E1", "2", "A"): ("E1r2", "E1r2-A-"),
    ("E1", "2", "B"): ("E1r2", "E1r2-B-"),
    ("Aplus", "1", "A+"): ("Aplus", "Aplus-pilot-"),
    ("Aplus2", "1", "A+"): ("Aplus2", "Aplus2-"),
}

KW = re.compile(r"^\s*(Given|When|Then|And|But|\*)\s+(.*\S)\s*$")
JAVA_ASSERT = re.compile(r"AssertionFailedError|java\.lang\.AssertionError|ComparisonFailure")


def task_file(exp, project, branch):
    if exp == "E1":
        return os.path.join(ROOT, "results", "E1", "inputs", f"{branch}-{project}.tasks.jsonl")
    if exp == "Aplus":
        return os.path.join(ROOT, "results", "Aplus", f"pilot.Aplus.{project}.tasks.jsonl")
    if exp == "Aplus2":
        return os.path.join(ROOT, "results", "Aplus2", "inputs", "A.tasks.jsonl")
    raise ValueError(exp)


def find(path, key, value):
    for line in open(path, encoding="utf-8"):
        if line.strip():
            rec = json.loads(line)
            if rec.get(key) == value:
                return rec
    return None


def steps_of(gherkin):
    """[(từ khoá chính, mẫu câu)] của các bước, dừng ở Examples; And/But lấy từ khoá trước đó."""
    out, last = [], None
    for ln in (gherkin or "").splitlines():
        if re.match(r"^\s*Examples\b", ln):
            break
        m = KW.match(ln)
        if not m:
            continue
        kw = m.group(1)
        if kw in ("And", "But", "*"):
            kw = last
        last = kw
        out.append((kw, m.group(2)))
    return out


def matches(template, text):
    pat = re.escape(template)
    pat = re.sub(r"\\<[^>]*?\\>|<[^>]*>", ".*", pat)
    return re.fullmatch(pat, text, re.S) is not None


def keyword_for(task, per_step, idx):
    req = task["requirement"]
    bg = steps_of(req["feature"].get("background"))
    sc = steps_of(req["scenario"]["gherkin"])
    cycle = bg + sc
    if not cycle:
        return None, False, 0
    kw, tpl = cycle[idx % len(cycle)]
    ok = matches(tpl, per_step[idx]["text"])
    n_then = sum(1 for k, _ in sc if k == "Then")
    return kw, ok, n_then


def la_assertion(project, err, tail):
    """Lỗi của bước trượt có phải assertion (phép so đã chạy) không."""
    if project == "algorand-sdk":
        return bool(JAVA_ASSERT.search(err))
    # behave in AssertionError là "ASSERT FAILED: <thông điệp>", exception khác là Traceback
    dau = (err.splitlines() or [""])[0][:60]
    if dau and "ASSERT FAILED" in tail and dau in tail.split("ASSERT FAILED", 1)[1]:
        return True
    if "Traceback" in tail:
        return False
    return not re.search(r"object has no attribute|is not subscriptable|not callable|Error\b", err)


def nhom(r):
    g = r["giai_thich"]
    if "context.table" in g:
        return "context.table"
    if "getRequestUrl" in g:
        return "getRequestUrl trước execute"
    if "setter" in g and "false" in g:
        return "setter boolean false"
    if "URL thô" in g:
        return "so chuỗi URL thô"
    if "foreign-array" in g or "ForeignArray" in g:
        return "sai kiểu tham số ABI"
    return "khác"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    rows = list(csv.DictReader(open(CSV, encoding="utf-8-sig")))
    api = [r for r in rows if r["nhan"] == "goi_sai_api"]
    print(f"fail_causes.csv: {len(rows)} lượt trượt, {len(api)} lượt goi_sai_api")

    ket_qua = []
    lech_mau = lech_oracle = 0
    for r in api:
        root, prefix = RUNS[(r["thi_nghiem"], r["luot"], r["nhanh"])]
        iid = r["instance_id"]
        project = iid.split("/", 1)[0]
        ex = None
        for path in sorted(glob.glob(os.path.join(ROOT, "results", root, "runs", prefix + project + "*",
                                                  project, "th", "exec.jsonl"))):
            rec = find(path, "item_id", iid)
            if rec is not None and rec.get("outcome") != "pass":
                ex = rec
                break
        if ex is None:
            raise SystemExit(f"không thấy exec.jsonl cho {r['thi_nghiem']} {r['luot']} {r['nhanh']} {iid}")
        task = find(task_file(r["thi_nghiem"], project, "A" if r["nhanh"] == "A+" else r["nhanh"]),
                    "instance_id", iid)
        steps = ex.get("per_step") or []
        idx = next(i for i, s in enumerate(steps) if s.get("result") == "failed")
        kw, khop, n_then = keyword_for(task, steps, idx)
        lech_mau += not khop
        lech_oracle += (n_then != (ex.get("bench_meta") or {}).get("n_oracle_steps"))
        err = str(steps[idx].get("error") or "")
        assertion = la_assertion(project, err, ex.get("stdout_tail") or "")
        then_dat_truoc = sum(1 for k, s in enumerate(steps[:idx])
                             if keyword_for(task, steps, k)[0] == "Then" and s.get("result") == "passed")
        if kw != "Then":
            loai = "1. chưa tới bước kiểm (trượt ở Given/When)"
        elif not assertion:
            loai = "2. tới bước Then nhưng đổ trước phép so (exception)"
        else:
            loai = "3. phép so đã chạy và trượt (assertion)"
        ket_qua.append(dict(r, kw=kw, loai=loai, nhom=nhom(r), then_dat_truoc=then_dat_truoc,
                            buoc=steps[idx]["text"], err=err.replace("\n", " ")[:110]))

    print(f"kiểm khớp vị trí bước với Gherkin: lệch {lech_mau}/{len(api)}; "
          f"số bước Then khác bench_meta.n_oracle_steps: {lech_oracle}/{len(api)}")
    print()
    print("Phân loại theo bước trượt đầu tiên (72 lượt goi_sai_api):")
    for loai, n in sorted(Counter(k["loai"] for k in ket_qua).items()):
        print(f"  {loai}: {n}")
    print()
    print("Theo nhóm lỗi (giai_thich trong fail_causes.csv) x loại:")
    bang = Counter((k["nhom"], k["loai"][:1]) for k in ket_qua)
    for g in sorted({k["nhom"] for k in ket_qua}):
        print(f"  {g:30s} loại1={bang[(g, '1')]:2d}  loại2={bang[(g, '2')]:2d}  loại3={bang[(g, '3')]:2d}")
    n3 = [k for k in ket_qua if k["loai"].startswith("3")]
    print()
    print(f"Phép so của bước trượt chưa chạy (loại 1 + 2): {len(ket_qua) - len(n3)}/72; "
          f"phép so đã chạy và trượt (loại 3): {len(n3)}/72")
    print(f"  trong loại 3, bỏ 2 ca so chuỗi URL thô (lỗi ở chính cách so): "
          f"{sum(1 for k in n3 if k['nhom'] != 'so chuỗi URL thô')}")
    truoc = Counter(k["loai"][:1] for k in ket_qua if k["then_dat_truoc"])
    print(f"Lượt đã qua ít nhất một bước Then trước bước trượt: {sum(truoc.values())}/72 "
          f"(loại1={truoc['1']}, loại2={truoc['2']}, loại3={truoc['3']})")
    print()
    print("Chi tiết loại 3:")
    for k in n3:
        print(f"  {k['thi_nghiem']} l{k['luot']} {k['nhanh']:2s} {k['instance_id']}  [{k['nhom']}]  {k['err']}")


if __name__ == "__main__":
    main()
