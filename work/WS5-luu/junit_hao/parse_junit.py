"""Đọc kết quả 2 lượt (trước/sau khi thêm JUnit của Hào), ghi 2 file csv.

- ket_qua_ca_ut.csv: mỗi ca UT một dòng (repo, test_id, ket_qua, thong_bao).
  ket_qua lấy thẳng từ JUnit XML: dat / truot / loi / bo_qua; khong_co nếu không thấy phương thức.
- do_phu.csv: mỗi repo x lượt một dòng: số test, đạt, trượt, bỏ qua; LINE và BRANCH (tử, mẫu, %).

Dùng: python3 parse_junit.py <work_truoc> <work_sau> <thư mục ra> <repo> ...
"""
import csv
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

# Phương thức JUnit của Hào tên TC_UT_xxxx, ứng với test_id TC-UT-xxxx
CASE_RE = re.compile(r"^TC_UT_(\d{4})")
HAO_CLASS_PREFIX = "Ws4Ut"


def suites(repo_dir):
    for xml_file in sorted((repo_dir / "build/test-results/test").glob("TEST-*.xml")):
        yield ET.parse(xml_file).getroot()


def outcome(case):
    if case.find("failure") is not None:
        return "truot", case.find("failure").get("message", "")
    if case.find("error") is not None:
        return "loi", case.find("error").get("message", "")
    if case.find("skipped") is not None:
        return "bo_qua", case.find("skipped").get("message", "") or ""
    return "dat", ""


def test_counts(repo_dir):
    c = {"dat": 0, "truot": 0, "loi": 0, "bo_qua": 0}
    for suite in suites(repo_dir):
        for case in suite.iter("testcase"):
            c[outcome(case)[0]] += 1
    return c


def coverage(repo_dir):
    root = ET.parse(repo_dir / "build/reports/jacoco/test/jacocoTestReport.xml").getroot()
    out = {}
    for counter in root.findall("counter"):  # chỉ counter tổng của báo cáo
        cov, miss = int(counter.get("covered")), int(counter.get("missed"))
        out[counter.get("type")] = (cov, cov + miss)
    return out


def pct(cov, tot):
    return f"{100 * cov / tot:.1f}" if tot else ""


def build_ok(repo_dir):
    meta = (repo_dir / "ws5_meta.txt").read_text()
    return "build_rc=0" in meta.splitlines()


def main():
    work_truoc, work_sau, out_dir = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    repos = sys.argv[4:]

    cov_rows, case_rows = [], []
    for repo in repos:
        for luot, work in (("truoc", work_truoc), ("sau", work_sau)):
            d = work / repo
            ok = build_ok(d)
            c = test_counts(d) if ok else {"dat": 0, "truot": 0, "loi": 0, "bo_qua": 0}
            cv = coverage(d) if ok else {}
            line, branch = cv.get("LINE", (0, 0)), cv.get("BRANCH", (0, 0))
            cov_rows.append({
                "repo": repo, "luot": luot, "build_ok": int(ok),
                "so_test": sum(c.values()), "dat": c["dat"], "truot": c["truot"] + c["loi"],
                "bo_qua": c["bo_qua"],
                "line_covered": line[0], "line_total": line[1], "line_cov_pct": pct(*line),
                "branch_covered": branch[0], "branch_total": branch[1], "branch_cov_pct": pct(*branch),
            })

        # Từng ca UT: chỉ lấy lớp test của Hào ở lượt "sau"
        found = {}
        for suite in suites(work_sau / repo):
            if not suite.get("name", "").split(".")[-1].startswith(HAO_CLASS_PREFIX):
                continue
            for case in suite.iter("testcase"):
                m = CASE_RE.match(case.get("name", ""))
                if m:
                    res, msg = outcome(case)
                    # Chỉ giữ dòng đầu của thông báo, bỏ xuống dòng cho csv gọn
                    found[f"TC-UT-{m.group(1)}"] = (res, msg.splitlines()[0] if msg else "")
        for tid in sorted(found):
            case_rows.append({"repo": repo, "test_id": tid,
                              "ket_qua": found[tid][0], "thong_bao": found[tid][1]})

    with open(out_dir / "do_phu.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(cov_rows[0]))
        w.writeheader()
        w.writerows(cov_rows)
    with open(out_dir / "ket_qua_ca_ut.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["repo", "test_id", "ket_qua", "thong_bao"])
        w.writeheader()
        w.writerows(case_rows)
    print((out_dir / "do_phu.csv").read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
