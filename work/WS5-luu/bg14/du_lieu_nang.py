"""BG-14: đề xuất dữ liệu nặng tách sang Zenodo.

Chỉ đọc, không sửa file nào. Quét mọi file git đang theo dõi, tính:
- tổng dung lượng, và theo thư mục cấp 1, cấp 2;
- file lặp (cùng SHA-256 ở nhiều chỗ), chỉ xét file từ 100 KB;
- file lớn nhất.
Ghi file_lap.tsv, file_lon.tsv và in bảng tóm tắt.
Dùng (từ gốc repo): python3 work/WS5-luu/bg14/du_lieu_nang.py
"""
import csv
import hashlib
import subprocess
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True,
                           text=True, check=True).stdout.strip())
MB = 1024 * 1024
DUP_MIN = 100 * 1024     # chỉ băm file từ 100 KB, file nhỏ lặp không đáng kể
BIG_MIN = 1 * MB         # "file lớn": từ 1 MB


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    rels = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True,
                          check=True).stdout.decode().split("\0")
    sizes = {r: (ROOT / r).stat().st_size for r in rels if r and (ROOT / r).is_file()}
    total = sum(sizes.values())

    by_dir1, by_dir2 = defaultdict(int), defaultdict(int)
    for r, s in sizes.items():
        parts = r.split("/")
        by_dir1[parts[0] if len(parts) > 1 else "(gốc)"] += s
        if len(parts) > 2:
            by_dir2["/".join(parts[:2])] += s

    groups = defaultdict(list)
    for r, s in sizes.items():
        if s >= DUP_MIN:
            groups[(sha256(ROOT / r), s)].append(r)
    dups = sorted(((k, v) for k, v in groups.items() if len(v) > 1),
                  key=lambda kv: -kv[0][1] * (len(kv[1]) - 1))
    saved = sum(s * (len(v) - 1) for (_, s), v in dups)

    with open(HERE / "file_lap.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["sha256_12", "kich_thuoc_mb", "so_ban", "mb_thua", "ten_file", "cac_duong_dan"])
        for (h, s), v in dups:
            names = sorted({Path(x).name for x in v})
            w.writerow([h[:12], f"{s / MB:.2f}", len(v), f"{s * (len(v) - 1) / MB:.1f}",
                        ",".join(names), " ; ".join(sorted(v))])

    big = sorted(((r, s) for r, s in sizes.items() if s >= BIG_MIN), key=lambda x: -x[1])
    with open(HERE / "file_lon.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["kich_thuoc_mb", "duong_dan"])
        for r, s in big:
            w.writerow([f"{s / MB:.2f}", r])

    print(f"File git theo dõi: {len(sizes)}, tổng {total / MB:.0f} MB")
    print("\nTheo thư mục cấp 1 (MB):")
    for d, s in sorted(by_dir1.items(), key=lambda x: -x[1])[:10]:
        print(f"  {s / MB:8.1f}  {d}")
    print("\nTheo thư mục cấp 2, từ 10 MB:")
    for d, s in sorted(by_dir2.items(), key=lambda x: -x[1]):
        if s >= 10 * MB:
            print(f"  {s / MB:8.1f}  {d}")
    print(f"\nFile lặp (từ 100 KB): {len(dups)} nhóm, bỏ bản lặp tiết kiệm {saved / MB:.0f} MB")
    for (h, s), v in dups[:8]:
        names = ",".join(sorted({Path(x).name for x in v}))
        print(f"  {s / MB:6.2f} MB × {len(v):3d} bản = thừa {s * (len(v) - 1) / MB:6.1f} MB  {names}")
    print(f"\nFile từ 1 MB: {len(big)}, tổng {sum(s for _, s in big) / MB:.0f} MB")
    print("Đã ghi work/WS5-luu/bg14/file_lap.tsv, file_lon.tsv")


if __name__ == "__main__":
    main()
