"""So số chính thức của Lưu với bản đối chiếu của Hào (chỉ đọc file của Hào).

Đọc ket_qua_ca_ut.csv, do_phu.csv (của Lưu) và work/WS4-hao/rq1_devbench.csv, do_phu.csv.
Ghi so_sanh_ca_ut.csv (từng ca) và in tóm tắt chỗ khớp, chỗ khác.
Dùng: python3 so_sanh.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
HAO = HERE.parents[1] / "WS4-hao"

# Kết quả JUnit của Lưu -> bộ (bien_dich, chay, dat) theo quy ước của Hào.
# Hào tính ca @Disabled (khong_anh_xa) là không biên dịch, không chạy, không đạt.
MAP = {
    "dat": ("co", "co", "co"),
    "truot": ("co", "co", "khong"),
    "loi": ("co", "co", "khong"),
    "bo_qua": ("khong", "khong", "khong"),
}


def read(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    luu = {(r["repo"], r["test_id"]): r for r in read(HERE / "ket_qua_ca_ut.csv")}
    hao = {(r["repo"], r["test_id"]): r for r in read(HAO / "rq1_devbench.csv")}

    rows, n_diff = [], 0
    for key in sorted(set(luu) | set(hao)):
        l, h = luu.get(key), hao.get(key)
        luu_tuple = MAP[l["ket_qua"]] if l else ("", "", "")
        hao_tuple = (h["bien_dich"], h["chay"], h["dat"]) if h else ("", "", "")
        khop = luu_tuple == hao_tuple
        n_diff += not khop
        rows.append({
            "repo": key[0], "test_id": key[1],
            "ket_qua_luu": l["ket_qua"] if l else "khong_co",
            "bien_dich_hao": hao_tuple[0], "chay_hao": hao_tuple[1], "dat_hao": hao_tuple[2],
            "khop": "co" if khop else "khong",
        })
    with open(HERE / "so_sanh_ca_ut.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    print(f"Từng ca: {len(rows)} ca, {len(rows) - n_diff} khớp, {n_diff} khác")
    for repo in sorted({r["repo"] for r in rows}):
        rr = [r for r in rows if r["repo"] == repo]
        cnt = lambda col: sum(r[col] == "co" for r in rr)  # noqa: E731
        luu_dat = sum(r["ket_qua_luu"] == "dat" for r in rr)
        luu_chay = sum(r["ket_qua_luu"] in ("dat", "truot", "loi") for r in rr)
        print(f"  {repo}: {len(rr)} ca | Lưu chạy {luu_chay}, đạt {luu_dat} | "
              f"Hào biên dịch {cnt('bien_dich_hao')}, chạy {cnt('chay_hao')}, đạt {cnt('dat_hao')}")

    # Độ phủ: so tử số và mẫu số, không chỉ %
    hao_cov = {(r["repo"], r["lan"]): r for r in read(HAO / "do_phu.csv")}
    print("Độ phủ (Lưu | Hào):")
    for r in read(HERE / "do_phu.csv"):
        h = hao_cov[(r["repo"], r["luot"])]
        luu_v = (r["line_covered"], r["line_total"], r["branch_covered"], r["branch_total"])
        hao_v = (h["line_phu"], h["line_tong"], h["branch_phu"], h["branch_tong"])
        so_test_note = "" if r["so_test"] == h["so_test"] else (
            f"; so_test Lưu {r['so_test']} (có {r['bo_qua']} bỏ qua) | Hào {h['so_test']}")
        print(f"  {r['repo']} {r['luot']}: dòng {luu_v[0]}/{luu_v[1]} | {hao_v[0]}/{hao_v[1]}, "
              f"nhánh {luu_v[2]}/{luu_v[3]} | {hao_v[2]}/{hao_v[3]} -> "
              f"{'khớp' if luu_v == hao_v else 'KHÁC'}; đạt {r['dat']} | {h['so_dat']}{so_test_note}")


if __name__ == "__main__":
    main()
