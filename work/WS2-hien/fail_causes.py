"""Sinh fail_causes.csv cho TASK WS2, Việc 4.

Phạm vi: mọi dòng outcome != pass của E1 (2 lượt, nhánh A và B),
A+ pilot (results/Aplus) và A+ mẫu vừa (results/Aplus2).
E1r2 dùng chung task A/B của E1.

Nhãn do script đề xuất theo luật trong fail_causes.md; cột duyet_boi do người
duyệt điền (AGENTS.md, quy tắc 8). Khi chạy lại, giữ cột duyet_boi của CSV cũ
nếu nhãn của dòng không đổi; không tự duyệt dòng mới. Chạy từ thư mục gốc repo:

    python work/WS2-hien/fail_causes.py
"""
import csv
import glob
import json
import os
import re
import sys
import urllib.parse

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
OUT = os.path.join(ROOT, "work", "WS2-hien", "fail_causes.csv")

SPECS = [
    ("E1", "E1", "E1-A-", 1, "A"),
    ("E1", "E1", "E1-B-", 1, "B"),
    ("E1", "E1r2", "E1r2-A-", 2, "A"),
    ("E1", "E1r2", "E1r2-B-", 2, "B"),
    ("Aplus", "Aplus", "Aplus-pilot-", 1, "A+"),
    ("Aplus2", "Aplus2", "Aplus2-", 1, "A+"),
]


def first_jsonl(path, key, value):
    if not os.path.exists(path):
        return None
    for line in open(path, encoding="utf-8"):
        if not line.strip():
            continue
        rec = json.loads(line)
        if rec.get(key) == value:
            return rec
    return None


def task_file(exp, project, branch):
    if exp in ("E1", "E1r2"):
        return os.path.join(ROOT, "results", "E1", "inputs", f"{branch}-{project}.tasks.jsonl")
    if exp == "Aplus":
        return os.path.join(ROOT, "results", "Aplus", f"pilot.Aplus.{project}.tasks.jsonl")
    if exp == "Aplus2":
        return os.path.join(ROOT, "results", "Aplus2", "inputs", "A.tasks.jsonl")
    raise ValueError(exp)


def read_code(pred):
    return "\n\n".join(f.get("code") or "" for f in (pred or {}).get("produced_files", []))


def line_with(code, needle):
    for line in code.splitlines():
        if needle in line:
            return line.strip()
    return ""


def step_blocks(code):
    blocks, cur = [], []
    for line in code.splitlines():
        if re.match(r"\s*@(given|when|then)\(", line) and cur:
            blocks.append("\n".join(cur))
            cur = [line]
        else:
            cur.append(line)
    if cur:
        blocks.append("\n".join(cur))
    return blocks


def block_for_step(code, step):
    for block in step_blocks(code):
        m = re.search(r"@(?:given|when|then)\((.*?)\)", block, re.S)
        if not m:
            continue
        dec = m.group(1).strip().strip('"')
        pat = re.sub(r"\{[^}]+\}", ".*", dec)
        try:
            if re.search(pat, step, re.I):
                return block
        except re.error:
            continue
    return ""


def expected_path(step):
    m = re.search(r'expect the path used to be "([^"]+)"', step)
    return m.group(1) if m else ""


def actual_path(err):
    m = re.search(r'but was: "([^"]+)"', err)
    if not m:
        m = re.search(r'Expecting actual:\s*\["([^"]+)"\]', err)
    return m.group(1) if m else ""


def query_keys(url):
    return set(urllib.parse.parse_qs(urllib.parse.urlsplit(url).query, keep_blank_values=True))


def classify(exp, branch, iid, step, err, code):
    """Trả về (nhãn, giải thích, bằng chứng). Luật ở fail_causes.md mục 3."""
    expected = expected_path(step)
    actual = actual_path(err)
    block = block_for_step(code, step)

    if ("different table" in err or "belong to the original table" in err) and "context.table" in code:
        line = (line_with(block, "column.table") or line_with(code, "column.table")
                or line_with(block, "context.table") or line_with(code, "context.table"))
        if "context.table" not in line:
            # Trường hợp assert nằm trong helper, còn `context.table` được truyền vào ở call site.
            call = line_with(block, "context.table") or line_with(code, "context.table")
            if call:
                line = f"{line} (gọi từ: {call})"
        return "goi_sai_api", (
            "`context.table` là None ở bước hiện tại (behave đặt lại theo bước), nên phép so "
            "`column.table` với bảng lấy từ `context.table` trượt dù cột thuộc đúng bảng."), \
            f"step `{step}`: `{err}`; code: `{line}`"

    if ("Document does not contain the added table" in err
            or "The added table is missing" in err
            or "The document does not contain the added table" in err) and "context.table" in code:
        line = (next((l.strip() for l in block.splitlines() if "assert" in l and "context.table" in l), "")
                or next((l.strip() for l in code.splitlines() if "assert" in l and "context.table" in l), "")
                or line_with(code, "context.table"))
        return "goi_sai_api", (
            "Bước hiện tại so `table == context.table`; `context.table` là None vì behave đặt lại theo bước, "
            "nên phép so trượt dù bảng đã được thêm vào document."), \
            f"step `{step}`: `{err}`; code: `{line}`"

    if "NoneType' object has no attribute" in err and "context.table" in code:
        attr = (re.search(r"has no attribute '([^']+)'", err) or [None, "?"])[1]
        line = (line_with(block, f"context.table.{attr}") or line_with(code, f"context.table.{attr}")
                or line_with(block, "context.table") or line_with(code, "context.table"))
        if "context.table" in line:
            why = ("Dùng `context.table` — thuộc tính reserved của behave — để lưu bảng. "
                   "Behave đặt lại `context.table = None` ở bước không có data table, nên bước hiện tại "
                   f"gọi `{attr}` trên None.")
        else:
            why = ("`context.table` là None ở bước hiện tại vì behave quản lý thuộc tính này theo từng bước; "
                   f"test dùng nó như biến state nên gọi `{attr}` trên None.")
        return "goi_sai_api", why, f"step `{step}`: `{err}`; code: `{line}`"

    if "Different number of parameters" in err:
        extra = "header-only" if "header-only=" in err else "?"
        return "goi_sai_api", (
            f"Gọi setter của tham số `{extra}` với giá trị false; SDK vẫn thêm tham số, "
            "trong khi kịch bản yêu cầu bỏ tham số khi giá trị là false."), \
            f"step `{step}`: `{err}`"

    if "getRequestUrl" in code and expected and actual:
        base = expected.split("?")[0]
        if actual.count(base) >= 2:
            return "goi_sai_api", (
                "Gọi `query.getRequestUrl()` trước `query.execute()`; SDK ghép path vào base URL, "
                "nên request bị lặp path hai lần."), \
                f"step `{step}`: `{err}`"
        ep, ap = query_keys(expected), query_keys(actual)
        if ap - ep:
            extra = ", ".join(sorted(ap - ep))
            return "goi_sai_api", (
                f"Gọi setter của tham số `{extra}` với giá trị false; SDK vẫn thêm tham số, "
                "trong khi kịch bản yêu cầu bỏ tham số khi giá trị là false."), \
                f"step `{step}`: `{err}`"
        if ep == ap and actual != expected:
            return "goi_sai_api", (
                "So sánh chuỗi URL thô; thứ tự tham số do thứ tự gọi setter quyết định, khác thứ tự "
                "trong kịch bản, nên chuỗi khác dù cùng tập tham số."), \
                f"step `{step}`: `{err}`"

    if "ForeignArray arg type not matching" in err or "addMethodArgument" in code and "IllegalArgumentException" in err:
        return "goi_sai_api", (
            "Giải mã tham số `application`/`asset` thành `long` rồi truyền vào "
            "`builder.addMethodArgument`; SDK cần tham chiếu foreign-array đúng kiểu, nên báo "
            "`ForeignArray arg type not matching`."), \
            f"step `{step}`: `{err}`"

    if "tzinfo" in err or re.search(r"expected datetime\.datetime", err):
        return "sai_gia_tri_ky_vong", (
            "Hằng số kỳ vọng `created` là datetime không có tzinfo; giá trị thật là datetime có "
            "tzinfo UTC, nên so sánh bằng trượt dù cùng thời điểm."), \
            f"step `{step}`: `{err}`"

    return "khac", "Lỗi không thuộc ba nhóm trên; cần đọc lại code và log.", f"step `{step}`: `{err}`"


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

    # Giữ cột duyet_boi của lần chạy trước nếu nhãn không đổi. Người duyệt
    # vẫn là người điền; script không tự duyệt dòng mới.
    old = {}
    if os.path.exists(OUT):
        for prev in csv.DictReader(open(OUT, encoding="utf-8-sig")):
            old[(prev["thi_nghiem"], prev["luot"], prev["nhanh"], prev["instance_id"])] = prev

    rows = []
    kept = 0
    for exp, root, prefix, luot, branch in SPECS:
        for path in sorted(glob.glob(os.path.join(ROOT, "results", root, "runs", prefix + "*", "*", "th", "instances.jsonl"))):
            th = os.path.dirname(path)
            for line in open(path, encoding="utf-8"):
                if not line.strip():
                    continue
                inst = json.loads(line)
                if inst.get("outcome") == "pass" and inst.get("passed") is not False:
                    continue
                iid = inst["instance_id"]
                project = inst.get("project") or ("python-docx" if "python-docx" in iid else "algorand-sdk")
                pred = first_jsonl(os.path.join(th, "predictions.norm.jsonl"), "instance_id", iid)
                ex = first_jsonl(os.path.join(th, "exec.jsonl"), "item_id", iid) or {}
                task = first_jsonl(task_file(exp, project, branch), "instance_id", iid)
                if task is None:
                    raise SystemExit(f"không thấy task cho {exp} {iid}")
                failed = [s for s in ex.get("per_step", []) if s.get("result") == "failed"]
                step = failed[0].get("text", "") if failed else ""
                err = str(failed[0].get("error") or "") if failed else ""
                code = read_code(pred)
                nhan, why, evidence = classify(exp, branch, iid, step, err, code)
                evidence = re.sub(r"\s+", " ", evidence).strip()[:600]
                key = (exp, str(luot), branch, iid)
                prev = old.get(key)
                approved = ""
                if prev and prev.get("nhan") == nhan and prev.get("duyet_boi", "").strip():
                    approved = prev["duyet_boi"].strip()
                    kept += 1
                rows.append({
                    "thi_nghiem": exp,
                    "luot": luot,
                    "nhanh": branch,
                    "instance_id": iid,
                    "outcome": inst.get("outcome"),
                    "nhan": nhan,
                    "giai_thich": why,
                    "bang_chung": evidence,
                    "de_xuat_boi": "ai",
                    "duyet_boi": approved,
                })

    order = {"E1": 0, "Aplus": 1, "Aplus2": 2}
    rows.sort(key=lambda r: (order[r["thi_nghiem"]], r["luot"], r["nhanh"], r["instance_id"]))
    with open(OUT, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "thi_nghiem", "luot", "nhanh", "instance_id", "outcome", "nhan",
            "giai_thich", "bang_chung", "de_xuat_boi", "duyet_boi",
        ])
        writer.writeheader()
        writer.writerows(rows)
    print(f"đã ghi {OUT} ({len(rows)} dòng)")
    from collections import Counter
    print("nhãn:", dict(Counter(r["nhan"] for r in rows)))
    print("theo thí nghiệm:", dict(Counter(r["thi_nghiem"] for r in rows)))
    print("giữ duyệt cũ:", kept)
    print("số dòng chưa duyệt:", sum(1 for r in rows if not r["duyet_boi"]))


if __name__ == "__main__":
    main()
