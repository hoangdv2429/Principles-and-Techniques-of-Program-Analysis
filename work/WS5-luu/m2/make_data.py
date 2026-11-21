"""Sinh gen/data.tex cho slide M2 từ ../build_baseline.csv.

Mọi con số trên slide (ô số liệu, bảng, biểu đồ) đều lấy từ file này.
Dùng: python3 make_data.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
CSV_PATH = HERE.parent / "build_baseline.csv"
OUT = HERE / "gen" / "data.tex"

# Kích thước biểu đồ (cm): 100% ứng với BAR_MAX.
BAR_MAX = 3.8
BAR_H = 0.28
GROUP_GAP = 0.85


def tex(s):
    return s.replace("_", r"\_").replace("%", r"\%")


def main():
    with open(CSV_PATH, encoding="utf-8") as f:
        repos = list(csv.DictReader(f))

    line = [float(r["line_cov_pct"]) for r in repos]
    branch = [float(r["branch_cov_pct"]) for r in repos]
    n_repo = len(repos)
    n_build = sum(r["build_ok"] == "1" for r in repos)
    n_test = sum(int(r["so_test"]) for r in repos)
    n_pass = sum(int(r["so_test_dat"]) for r in repos)
    n_branch_below = sum(b < l for l, b in zip(line, branch))

    out = [
        "% Sinh tự động bởi make_data.py từ build_baseline.csv. Không sửa tay.",
        rf"\newcommand{{\nRepo}}{{{n_repo}}}",
        rf"\newcommand{{\nBuild}}{{{n_build}}}",
        rf"\newcommand{{\nTest}}{{{n_test}}}",
        rf"\newcommand{{\nPass}}{{{n_pass}}}",
        rf"\newcommand{{\minLine}}{{{round(min(line))}}}",
        rf"\newcommand{{\maxLine}}{{{round(max(line))}}}",
        rf"\newcommand{{\nBranchBelow}}{{{n_branch_below}}}",
        rf"\newcommand{{\jdkVer}}{{{repos[0]['jdk']}}}",
    ]

    # Các dòng của bảng
    rows = []
    for r in repos:
        rows.append(
            f"{tex(r['repo'])} & {r['so_test']} & {r['so_test_dat']} & "
            f"{float(r['line_cov_pct']):.1f} & {float(r['branch_cov_pct']):.1f} & "
            f"{float(r['thoi_gian_s']):.1f} \\\\"
        )
    out.append(r"\newcommand{\baselineRows}{" + "\n".join(rows) + "}")

    # Biểu đồ cột ngang: mỗi repo 2 cột (phủ dòng, phủ nhánh)
    chart = []
    total_h = n_repo * GROUP_GAP
    for tick in range(0, 101, 25):
        x = tick / 100 * BAR_MAX
        chart.append(rf"\draw[gridline] ({x:.2f},0) -- ({x:.2f},{-total_h:.2f});")
        chart.append(rf"\node[ticklabel] at ({x:.2f},{-total_h - 0.25:.2f}) {{{tick}}};")
    for i, r in enumerate(repos):
        top = -i * GROUP_GAP - 0.15
        for j, (val, style) in enumerate([(line[i], "barline"), (branch[i], "barbranch")]):
            y0 = top - j * BAR_H
            x1 = val / 100 * BAR_MAX
            chart.append(rf"\fill[{style}] (0,{y0:.2f}) rectangle ({x1:.2f},{y0 - BAR_H + 0.04:.2f});")
            chart.append(rf"\node[vallabel] at ({x1:.2f},{y0 - BAR_H / 2 + 0.02:.2f}) {{{val:.1f}}};")
        chart.append(rf"\node[repolabel] at (-0.1,{top - BAR_H + 0.02:.2f}) {{{tex(r['repo'])}}};")
    out.append(r"\newcommand{\coverageBars}{" + "\n".join(chart) + "}")

    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Đã ghi {OUT}")
    print(dict(n_repo=n_repo, n_build=n_build, n_test=n_test, n_pass=n_pass,
               min_line=min(line), max_line=max(line), n_branch_below=n_branch_below))


if __name__ == "__main__":
    main()
