#!/usr/bin/env python3
"""Một ca test đạt nhưng bỏ sót lỗi, dùng cho slide `ca_sot_loi`.

Ca: python-docx/features/par-access-inner-content.feature:7, có ở cả A và B, cả hai lượt của E1.
Đọc kết quả chấm có sẵn trong results/E1 và results/E1r2; không chạy test, không chấm lại.

    python3 ca_sot_loi.py           # ghi ca_sot_loi.json
    python3 ca_sot_loi.py --check   # so với file đang có, sai thì thoát khác 0
"""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "phan-tich-ca"))
import common as C  # noqa: E402

CA = "python-docx/features/par-access-inner-content.feature:7"
RA = os.path.join(HERE, "ca_sot_loi.json")


def tinh():
    man = C.manifest("python-docx")
    d = {"ca": CA, "luot": {}}
    song = {}
    for nhan in ("A1", "A2", "B1", "B2"):
        r = C.runs(nhan)[CA]
        mu = C.mutants(r)
        cov = {f: set(v) for f, v in (C.exec_record(r).get("coverage_lines") or {}).items()}
        ds = []
        for m in sorted(k for k, o in mu.items() if o == "passed"):
            x = man[m]
            toi = bool(cov.get(x["file"], set()) & set(range(x["start_line"], x["end_line"] + 1)))
            ds.append({"id": m, "file": x["file"], "dong": x["start_line"], "loai": x["operator"], "chay_toi": toi})
        ma = C.code(r)
        song[nhan] = [x["id"] for x in ds]
        d["luot"][nhan] = {
            "dat": r["passed"], "kc": r["kill_complete"], "mutant": len(mu), "bi_bat": len(mu) - len(ds),
            "con_song": len(ds), "recall": round(r["recall"], 4), "coverage_j": round(r["coverage_j"], 4),
            "mo_file_mau": C.opens_fixture(ma), "khang_dinh": "assert actual is expected" in ma, "song": ds,
        }
    d["b_hai_luot_song_trung_nhau"] = song["B1"] == song["B2"]
    d["b_song_khong_chay_toi"] = sum(not x["chay_toi"] for x in d["luot"]["B1"]["song"])
    # cùng nguồn bài học: python-docx, test đạt của E1, theo cách dựng dữ liệu (tính sau khi xem số)
    nhom = {"mo_file_mau": [0, 0], "tu_dung": [0, 0]}
    for nhan in ("A1", "A2", "B1", "B2"):
        for iid, r in C.runs(nhan).items():
            if iid.startswith("python-docx") and r["passed"]:
                g = nhom["mo_file_mau" if C.opens_fixture(C.code(r)) else "tu_dung"]
                g[0] += bool(r["kill_complete"])
                g[1] += 1
    d["python_docx_dat"] = {k: {"kc": a, "dat": b, "pct": round(100 * a / b)} for k, (a, b) in nhom.items()}
    return d


def main():
    chu = json.dumps(tinh(), ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        if open(RA, encoding="utf-8").read() != chu:
            sys.exit("ca_sot_loi.json KHÁC số tính lại")
        print("ca_sot_loi.json khớp số tính lại")
        return
    open(RA, "w", encoding="utf-8").write(chu)
    print("đã ghi", RA)


if __name__ == "__main__":
    main()
