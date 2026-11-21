"""Đọc kết quả build của từng repo (đã chạy xong) và ghi build_baseline.csv.

Dùng: python3 parse_results.py <thư mục chứa bản sao các repo> <file csv ra> <repo1> <repo2> ...
"""
import csv
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

COLUMNS = ["repo", "build_ok", "jdk", "so_test", "so_test_dat", "thoi_gian_s",
           "line_cov_pct", "branch_cov_pct", "ghi_chu"]


def read_meta(repo_dir):
    meta = {}
    path = repo_dir / "ws5_meta.txt"
    if path.exists():
        for line in path.read_text().splitlines():
            key, _, value = line.partition("=")
            meta[key] = value
    return meta


def count_tests(repo_dir):
    """Cộng số test từ các file JUnit XML của task test."""
    total = failed = skipped = 0
    failed_names = []
    for xml_file in sorted((repo_dir / "build/test-results/test").glob("TEST-*.xml")):
        suite = ET.parse(xml_file).getroot()
        total += int(suite.get("tests", 0))
        skipped += int(suite.get("skipped", 0))
        for case in suite.iter("testcase"):
            if case.find("failure") is not None or case.find("error") is not None:
                failed += 1
                failed_names.append(f"{suite.get('name').split('.')[-1]}.{case.get('name')}")
    passed = total - failed - skipped
    return total, passed, skipped, failed_names


def coverage(repo_dir):
    """Lấy % LINE và BRANCH ở mức toàn báo cáo JaCoCo."""
    report = repo_dir / "build/reports/jacoco/test/jacocoTestReport.xml"
    if not report.exists():
        return "", ""
    root = ET.parse(report).getroot()
    result = {}
    # Chỉ lấy counter con trực tiếp của <report> (tổng toàn repo).
    for counter in root.findall("counter"):
        missed, covered = int(counter.get("missed")), int(counter.get("covered"))
        total = missed + covered
        result[counter.get("type")] = f"{100 * covered / total:.1f}" if total else ""
    return result.get("LINE", ""), result.get("BRANCH", "")


def row_for(repo_dir):
    meta = read_meta(repo_dir)
    notes = []
    build_ok = meta.get("build_rc") == "0"
    total, passed, skipped, failed_names = count_tests(repo_dir) if build_ok else (0, 0, 0, [])
    line_cov, branch_cov = coverage(repo_dir) if build_ok else ("", "")

    note_file = repo_dir / "ws5_note.txt"
    if note_file.exists():
        notes.append(note_file.read_text().strip())
    if not build_ok:
        notes.append(f"biên dịch lỗi, xem logs/{repo_dir.name}_build.log")
    elif meta.get("test_rc") != "0":
        notes.append(f"gradle test thoát mã {meta.get('test_rc')}")
    if skipped:
        notes.append(f"{skipped} test bị bỏ qua")
    if failed_names:
        notes.append("trượt: " + ", ".join(failed_names))
    if build_ok and branch_cov == "":
        notes.append("không có nhánh để đo")

    return {
        "repo": repo_dir.name,
        "build_ok": int(build_ok),
        "jdk": meta.get("jdk", ""),
        "so_test": total,
        "so_test_dat": passed,
        "thoi_gian_s": meta.get("seconds", ""),
        "line_cov_pct": line_cov,
        "branch_cov_pct": branch_cov,
        "ghi_chu": "; ".join(notes),
    }


def main():
    work_dir, out_csv, repos = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
    with open(out_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLUMNS)
        writer.writeheader()
        for repo in repos:
            writer.writerow(row_for(work_dir / repo))
    print(out_csv.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
