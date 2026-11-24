#!/usr/bin/env python3
"""Việc 3: chọn mẫu ngẫu nhiên 10% số ca UT, phân tầng theo feature, seed 20261118.

Mỗi feature lấy ceil(10% × số ca của feature), ít nhất 1 ca, để feature nhỏ vẫn có mặt trong mẫu.
Danh sách ca lấy từ file đặc tả UT (không đọc nhãn), sắp theo test_id trước khi chọn
để kết quả chỉ phụ thuộc vào seed.

Ca nào được nêu tên trong codebook.md (làm ví dụ, hay để minh hoạ luật) thì bị loại khỏi mẫu:
Hiền mã hoá lại có đọc codebook, nên những ca đó đã lộ nhãn.

Chạy từ thư mục gốc repo:
    python3 work/WS3-thuyanh/sample.py            # pilot (Aplus)  -> recode_sample.csv
    python3 work/WS3-thuyanh/sample.py Aplus2     # A+ mẫu vừa     -> recode_sample_Aplus2.csv
"""
import csv
import glob
import json
import math
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
SEED = 20261118
RATE = 0.10


def cases(exp):
    by_feat = {}
    for d in sorted(glob.glob(str(ROOT / f"results/{exp}/masterba/*"))):
        feat = Path(d).name
        ids = []
        for p in sorted(glob.glob(f"{d}/json/test_ut/DOC-TEST_UT-*.json")):
            ids += [i["test_id"] for i in json.load(open(p, encoding="utf-8"))["content"]["items"]]
        if ids:
            by_feat[feat] = sorted(ids)
    return by_feat


def codebook_cases(features):
    """(feature, test_id) được nêu trong codebook: số ca gán cho feature được nhắc gần nhất trước nó trên cùng dòng."""
    import re
    text = (HERE / "codebook.md").read_text(encoding="utf-8")
    tok = re.compile(r"`?(" + "|".join(map(re.escape, sorted(features, key=len, reverse=True))) + r")`?|(?:TC-UT-)?\b(\d{4})\b")
    out = set()
    for line in text.splitlines():
        cur = None
        for m in tok.finditer(line):
            if m.group(1):
                cur = m.group(1)
            elif cur and m.group(2):
                out.add((cur, f"TC-UT-{m.group(2)}"))
    return out


def main():
    exp = sys.argv[1] if len(sys.argv) > 1 else "Aplus"
    out = HERE / ("recode_sample.csv" if exp == "Aplus" else f"recode_sample_{exp}.csv")
    rng = random.Random(SEED)
    rows, total = [], 0
    allc = cases(exp)
    skip = codebook_cases(allc)
    for feat, ids in allc.items():
        k = max(1, math.ceil(RATE * len(ids)))
        pool = [t for t in ids if (feat, t) not in skip]
        pick = sorted(rng.sample(pool, k))
        rows += [(exp, feat, t) for t in pick]
        total += len(ids)
        excl = [t for t in ids if (feat, t) in skip]
        print(f"{feat:<28} {len(ids):>3} ca (loại {len(excl)} ca nêu trong codebook) -> lấy {k}: {', '.join(pick)}")
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["thi_nghiem", "feature", "test_id"])
        w.writerows(rows)
    print(f"Tổng {len(rows)}/{total} ca ({len(rows) / total:.1%}) -> {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
