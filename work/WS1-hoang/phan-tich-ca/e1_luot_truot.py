"""E1 (và A+): phân loại nguyên nhân các lượt trượt bằng cách đọc test và thông báo lỗi.

Benchmark xếp mọi lượt trượt vào assertion_failure. Script này tách theo nguyên nhân:
  context.table : test python-docx gán `context.table = ...` (tên behave dành cho bảng dữ liệu
                  của step, bị ghi đè thành None ở step sau)
  url           : test algorand *_paths ra URL khác kịch bản (thừa tham số, lặp đường dẫn)
  khac          : còn lại, in kèm thông báo lỗi để đọc tay
Chạy: python3 work/WS1-hoang/phan-tich-ca/e1_luot_truot.py
"""
import collections
import re
from common import runs, code, exec_record, first_failure, short

LABELS = ["A1", "A2", "B1", "B2", "A+pilot", "A+1", "A+2"]


def cause(iid, src, err):
    if iid.startswith("python-docx") and re.search(r"context\.table\s*=", src):
        return "context.table"
    if "_paths.feature" in iid and "expected" in err and "but was" in err:
        return "url"
    if "_paths.feature" in iid and ("Different number of parameters" in err or "/v2/" in err):
        return "url"
    return "khac"


print("## Nguyên nhân lượt trượt theo lượt chạy\n")
print("| Lượt | Số lượt chạy | Trượt | context.table | url | khác |")
print("|---|---|---|---|---|---|")
others = []
for lab in LABELS:
    R = runs(lab)
    c = collections.Counter()
    for iid, r in sorted(R.items()):
        if r["passed"]:
            continue
        step, err = first_failure(r)
        k = cause(iid, code(r), err)
        c[k] += 1
        if k == "khac":
            others.append((lab, short(iid), err[:160]))
    n_fail = sum(c.values())
    print(f"| {lab} | {len(R)} | {n_fail} | {c['context.table']} | {c['url']} | {c['khac']} |")

print("\n## Lượt trượt thuộc nhóm khác\n")
for lab, iid, err in others:
    print(f"- {lab} `{iid}`: {err}")

print("\n## Đối chứng: test python-docx có gán context.table thì đạt hay trượt\n")
print("| Lượt | Gán context.table: đạt / trượt | Không gán: đạt / trượt |")
print("|---|---|---|")
for lab in LABELS:
    c = collections.Counter()
    for iid, r in runs(lab).items():
        if iid.startswith("python-docx"):
            c[(bool(re.search(r"context\.table\s*=", code(r))), r["passed"])] += 1
    print(f"| {lab} | {c[(True, True)]} / {c[(True, False)]} | {c[(False, True)]} / {c[(False, False)]} |")

print("\n## Lượt trượt do context.table: thông báo lỗi và cảnh báo của behave\n")
print("Cảnh báo `ContextMaskWarning` chỉ thấy được khi nó còn trong `stdout_tail` (phần cuối đầu ra) của exec.jsonl.\n")
print("| Lượt | Trượt do context.table | Lỗi 'NoneType' | ASSERT FAILED | Có ContextMaskWarning trong stdout_tail |")
print("|---|---|---|---|---|")
asserts = []
no_warn_tails = []
for lab in LABELS:
    c = collections.Counter()
    for iid, r in sorted(runs(lab).items()):
        if r["passed"] or cause(iid, code(r), first_failure(r)[1]) != "context.table":
            continue
        err = first_failure(r)[1]
        c["n"] += 1
        c["none" if "NoneType" in err else "assert"] += 1
        if "NoneType" not in err:
            asserts.append((lab, short(iid), err[:90]))
        tail = exec_record(r).get("stdout_tail") or ""
        c["warn"] += "ContextMaskWarning" in tail
        no_warn_tails.append(len(tail)) if "ContextMaskWarning" not in tail else None
    print(f"| {lab} | {c['n']} | {c['none']} | {c['assert']} | {c['warn']} |")
cap = max(no_warn_tails, default=0)
print(f"\nLượt không thấy cảnh báo: {len(no_warn_tails)}; trong đó {sum(n == cap for n in no_warn_tails)} lượt có stdout_tail dài đúng mức tối đa {cap} ký tự (đầu ra bị cắt).")
print("\nLượt trượt do context.table mà thông báo không phải 'NoneType':\n")
for lab, iid, err in asserts:
    print(f"- {lab} `{iid}`: {err}")
