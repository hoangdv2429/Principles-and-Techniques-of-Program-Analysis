#!/usr/bin/env python3
"""Đọc kết quả của run.sh, ghi rq1_devbench.csv và do_phu.csv.

Dùng: python3 parse_rq1.py WORK_DIR WS4_DIR repo [repo ...]

Mỗi repo có 2 thư mục trong WORK_DIR: <repo>-truoc và <repo>-sau, mỗi thư mục có ws5_meta.txt
(do work/WS5-luu/run_in_container.sh ghi), JUnit XML ở build/test-results/test/ và báo cáo
JaCoCo ở build/reports/jacoco/test/jacocoTestReport.xml.

rq1_devbench.csv: mỗi dòng là một ca UT trong junit/<repo>/ghi_chu.csv (đủ mọi ca).
- Phương thức JUnit tên TC_UT_xxxx ứng với test_id TC-UT-xxxx.
- bien_dich: co nếu bước testClasses của lượt "sau" thành công.
- chay: co nếu ca có trong JUnit XML và không bị skip.
- dat: co nếu chạy và không có <failure>/<error>.
- ly_do_truot: dòng đầu của thông báo lỗi trong JUnit XML (tối đa 200 ký tự).
- Ca có muc_anh_xa = khong_anh_xa (code không có API để viết test): phương thức JUnit chỉ giữ
  test_id và bị @Disabled; tính bien_dich = chay = dat = khong.
- dac_ta_dung_prd, ghi_chu: lấy nguyên từ junit/<repo>/ghi_chu.csv (dac_ta_dung_prd do Hào điền).
- muc_anh_xa (du, dien_giai, mot_phan, khong_anh_xa): lấy từ ghi_chu.csv, thêm sau review PR #16 để
  người chỉ đọc CSV phân biệt được "đạt" của ca mot_phan với ca du. Đặt cuối để giữ nguyên 8 cột của TASK.md.

do_phu.csv: độ phủ dòng và nhánh toàn repo (counter cấp report của JaCoCo) cho 2 lượt.
"""
import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

COLS = ["repo", "test_id", "bien_dich", "chay", "dat", "ly_do_truot", "dac_ta_dung_prd", "ghi_chu", "muc_anh_xa"]


def meta(d: Path) -> dict:
    out = {}
    f = d / "ws5_meta.txt"
    if f.exists():
        for line in f.read_text().splitlines():
            k, _, v = line.partition("=")
            out[k] = v
    return out


def testcases(d: Path):
    for xml in sorted((d / "build/test-results/test").glob("*.xml")):
        yield from ET.parse(xml).getroot().iter("testcase")


def junit_results(d: Path) -> dict:
    """{tên phương thức: (chay, dat, ly_do)}."""
    res = {}
    for tc in testcases(d):
        name = tc.get("name", "").split("(")[0]
        if tc.find("skipped") is not None:
            res[name] = ("khong", "khong", "skipped")
            continue
        bad = tc.find("failure")
        if bad is None:
            bad = tc.find("error")
        if bad is None:
            res[name] = ("co", "co", "")
        else:
            msg = (bad.get("message") or "").strip().splitlines()
            res[name] = ("co", "khong", (msg[0] if msg else bad.get("type", ""))[:200])
    return res


def count_tests(d: Path) -> tuple:
    total = passed = 0
    for tc in testcases(d):
        if tc.find("skipped") is not None:
            continue
        total += 1
        if tc.find("failure") is None and tc.find("error") is None:
            passed += 1
    return total, passed


def coverage(d: Path) -> dict:
    xml = d / "build/reports/jacoco/test/jacocoTestReport.xml"
    out = {}
    if xml.exists():
        for c in ET.parse(xml).getroot().findall("counter"):  # cấp report = toàn repo
            miss, cov = int(c.get("missed")), int(c.get("covered"))
            out[c.get("type")] = (cov, miss + cov)
    return out


def pct(pair) -> str:
    cov, tot = pair
    return f"{100 * cov / tot:.1f}" if tot else ""


def main() -> None:
    work, ws4, repos = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
    rows, cov_rows = [], []
    for repo in repos:
        sau = work / f"{repo}-sau"
        built = meta(sau).get("build_rc") == "0"
        results = junit_results(sau) if built else {}
        with open(ws4 / "junit" / repo / "ghi_chu.csv", encoding="utf-8", newline="") as f:
            for g in csv.DictReader(f):
                tid = g["test_id"]
                chay, dat, ly_do = results.get(tid.replace("-", "_"), ("khong", "khong", "khong co trong bao cao JUnit"))
                bien_dich = "co" if built else "khong"
                if not built:
                    chay, dat, ly_do = "khong", "khong", "khong bien dich duoc"
                elif g.get("muc_anh_xa") == "khong_anh_xa":
                    if chay != "khong":
                        sys.exit(f"{repo} {tid}: muc_anh_xa=khong_anh_xa nhung test van chay")
                    bien_dich, ly_do = "khong", "khong co API tuong ung trong code (khong_anh_xa)"
                rows.append({"repo": repo, "test_id": tid, "bien_dich": bien_dich, "chay": chay, "dat": dat,
                             "ly_do_truot": ly_do, "dac_ta_dung_prd": g.get("dac_ta_dung_prd", ""),
                             "ghi_chu": g.get("ghi_chu", ""), "muc_anh_xa": g.get("muc_anh_xa", "")})
        for lan in ("truoc", "sau"):
            d = work / f"{repo}-{lan}"
            c = coverage(d)
            total, passed = count_tests(d)
            line, branch = c.get("LINE", (0, 0)), c.get("BRANCH", (0, 0))
            cov_rows.append({"repo": repo, "lan": lan, "so_test": total, "so_dat": passed,
                             "line_cov": pct(line), "line_phu": line[0], "line_tong": line[1],
                             "branch_cov": pct(branch), "branch_phu": branch[0], "branch_tong": branch[1]})

    with open(ws4 / "rq1_devbench.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLS, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    with open(ws4 / "do_phu.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cov_rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(cov_rows)

    for repo in repos:
        r = [x for x in rows if x["repo"] == repo]
        n = len(r)
        bd = sum(x["bien_dich"] == "co" for x in r)
        ch = sum(x["chay"] == "co" for x in r)
        dt = sum(x["dat"] == "co" for x in r)
        print(f"{repo}: {n} ca UT; bien dich {bd}/{n}, chay {ch}/{n}, dat {dt}/{n}")
    for c in cov_rows:
        print(f"{c['repo']} {c['lan']}: {c['so_dat']}/{c['so_test']} test dat; "
              f"line {c['line_cov']}% ({c['line_phu']}/{c['line_tong']}), "
              f"branch {c['branch_cov']}% ({c['branch_phu']}/{c['branch_tong']})")


if __name__ == "__main__":
    main()
