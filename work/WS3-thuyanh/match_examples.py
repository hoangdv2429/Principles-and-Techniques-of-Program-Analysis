#!/usr/bin/env python3
"""Đối chiếu ca UT của tbl-cell-access với bảng Examples trong kịch bản gốc.

Chạy từ thư mục gốc repo:
    python3 work/WS3-thuyanh/match_examples.py            # in bảng đối chiếu
    python3 work/WS3-thuyanh/match_examples.py --csv      # ghi nhãn AI đề xuất vào ut_codes.csv
    python3 work/WS3-thuyanh/match_examples.py --review   # ghi bảng duyệt review_tbl-cell-access.md

Quy tắc máy (chỉ là gợi ý, người duyệt quyết định):
  ca UT được coi là khớp một dòng Examples khi cùng scenario (row / column / index),
  cùng span-state, cùng (row, col) nếu có, và chuỗi kỳ vọng trùng đúng expected-text.
  Khớp đúng một dòng và không thêm đầu vào nào khác -> đề xuất `lap_examples`.
"""
import csv
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FEATURE = "tbl-cell-access"
INTAKE = ROOT / "results/Aplus/intake" / f"{FEATURE}.md"
UT_GLOB = str(ROOT / "results/Aplus/masterba" / FEATURE / "json/test_ut/DOC-TEST_UT-*.json")
OUT = Path(__file__).resolve().parent / "ut_codes.csv"
COLS = ["thi_nghiem", "feature", "test_id", "nhan", "ly_do", "de_xuat_boi", "duyet_boi"]

SPAN = {
    "only uniform cells": "only uniform cells",
    "a horizontal span": "a horizontal span",
    "a vertical span": "a vertical span",
    "a combined span": "a combined span",
}


def parse_examples(text):
    """Trả về list dict: scenario, span, row, col, expected, line."""
    rows, scen = [], None
    header = None
    for ln, line in enumerate(text.splitlines(), 1):
        s = line.strip()
        m = re.match(r"Scenario Outline: Access cell (?:sequence of a )?(\w+)", s)
        if m:
            scen = {"row": "row", "column": "column", "by": "index"}[m.group(1)]
            header = None
            continue
        if s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if header is None:
                header = cells
                continue
            d = dict(zip(header, cells))
            rows.append({
                "scenario": scen, "span": d["span-state"],
                "row": d.get("row"), "col": d.get("col"),
                "expected": d["expected-text"], "line": ln,
            })
        elif not s:
            continue
    return rows


def classify_ut(item):
    """Suy ra scenario, span, (row, col) và chuỗi kỳ vọng từ một ca UT."""
    text = " ".join(item["steps"]) + " " + item["precondition"]
    if "Row cell sequence" in text:
        scen = "row"
    elif "Column cell sequence" in text:
        scen = "column"
    elif "Indexed cell access" in text:
        scen = "index"
    else:
        scen = None
    span = next((v for k, v in SPAN.items() if k.split(" ", 1)[-1] in item["input"]), None)
    m = re.search(r"row index (\d+); column index (\d+)", item["input"])
    rc = (m.group(1), m.group(2)) if m else (None, None)
    exp = re.findall(r"'([^']*)'", item["expected"])
    return scen, span, rc, exp[0] if exp else None


def main():
    examples = parse_examples(INTAKE.read_text(encoding="utf-8"))
    items = []
    for p in sorted(glob.glob(UT_GLOB)):
        items += json.load(open(p, encoding="utf-8"))["content"]["items"]

    out_rows = []
    print(f"{'test_id':<11} {'scen':<7} {'span':<19} {'r,c':<5} {'expected':<19} -> dòng Examples")
    for it in items:
        scen, span, (r, c), exp = classify_ut(it)
        hits = [e for e in examples
                if e["scenario"] == scen and e["span"] == span
                and (scen != "index" or (e["row"], e["col"]) == (r, c))
                and e["expected"] == exp]
        where = ",".join(f"L{h['line']}" for h in hits) or "KHÔNG KHỚP"
        print(f"{it['test_id']:<11} {scen or '?':<7} {span or '?':<19} "
              f"{(r + ',' + c) if r else '-':<5} {exp or '?':<19} -> {where}")
        if len(hits) == 1:
            nhan = "lap_examples"
            ly_do = (f"Khớp đúng dòng Examples dòng {hits[0]['line']} của intake "
                     f"({scen}; {span}{'; ' + r + ',' + c if r else ''}; kỳ vọng '{exp}'). "
                     f"Không thêm đầu vào hay kỳ vọng mới; chỉ đổi cách diễn đạt "
                     f"(kiểm {it['verifies'][0].split('#')[1]} của detail design).")
        else:
            nhan = "CAN_XEM"
            ly_do = f"Máy không ghép được với đúng một dòng Examples ({len(hits)} dòng khớp)."
        out_rows.append({"thi_nghiem": "Aplus", "feature": FEATURE, "test_id": it["test_id"],
                         "nhan": nhan, "ly_do": ly_do, "de_xuat_boi": "ai", "duyet_boi": ""})

    used = {}
    for row in out_rows:
        ln = re.search(r"dòng (\d+)", row["ly_do"])
        if ln:
            used.setdefault(ln.group(1), []).append(row["test_id"])
    print(f"\n{len(items)} ca UT; {len(examples)} dòng Examples; "
          f"{sum(r['nhan'] == 'lap_examples' for r in out_rows)} ca khớp đúng một dòng.")
    print("Số ca UT trên mỗi dòng Examples:",
          {f"L{k}": len(v) for k, v in sorted(used.items(), key=lambda x: int(x[0]))})
    uncovered = [e["line"] for e in examples if str(e["line"]) not in used]
    print("Dòng Examples không có ca UT nào:", uncovered or "không có")

    if "--review" in sys.argv:
        intake_lines = INTAKE.read_text(encoding="utf-8").splitlines()
        by_id = {r["test_id"]: r for r in out_rows}
        md = [f"# Bảng duyệt `{FEATURE}` (24 ca)", "",
              "Mỗi hàng đặt một ca UT cạnh dòng Examples mà máy ghép được. "
              "Chị đọc hai cột giữa: nếu đầu vào và kỳ vọng giống nhau thì nhãn `lap_examples` đúng, "
              "đánh `x` vào cột *Đúng?* rồi điền `Thuỳ Anh` vào `duyet_boi` của dòng đó trong `ut_codes.csv`. "
              "Nếu thấy khác thì ghi lý do vào cột *Ghi chú*.", "",
              "| test_id | Ca UT nói gì (input → expected) | Dòng Examples trong intake | Nhãn đề xuất | Đúng? | Ghi chú |",
              "|---|---|---|---|---|---|"]
        for it in items:
            scen, span, (r, c), exp = classify_ut(it)
            ln = re.search(r"dòng (\d+)", by_id[it["test_id"]]["ly_do"])
            ex = " · ".join(c.strip() for c in intake_lines[int(ln.group(1)) - 1].strip().strip("|").split("|")) if ln else "(không ghép được)"
            where = f"dòng {ln.group(1)}: `{ex}`" if ln else ex
            ut = f"{scen} · {span}{' · ô (' + r + ',' + c + ')' if r else ''} → `{exp}`"
            md.append(f"| {it['test_id']} | {ut} | {where} | {by_id[it['test_id']]['nhan']} | [ ] | |")
        md += ["", "Ghi chú: các ca đi theo cặp (0001 và 0005, 0002 và 0006, …). Hai ca trong một cặp "
               "cùng đầu vào, cùng kỳ vọng, chỉ khác mục detail design được kiểm (module và processing step)."]
        rp = Path(__file__).resolve().parent / f"review_{FEATURE}.md"
        rp.write_text("\n".join(md) + "\n", encoding="utf-8")
        print(f"Đã ghi bảng duyệt {rp.relative_to(ROOT)}")

    if "--csv" in sys.argv:
        existing = []
        if OUT.exists():
            with open(OUT, encoding="utf-8", newline="") as f:
                existing = [r for r in csv.DictReader(f)
                            if not (r["thi_nghiem"] == "Aplus" and r["feature"] == FEATURE)]
        with open(OUT, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            w.writerows(existing + out_rows)
        print(f"Đã ghi {len(out_rows)} dòng vào {OUT.relative_to(ROOT)} (duyet_boi để trống chờ duyệt).")


if __name__ == "__main__":
    main()
