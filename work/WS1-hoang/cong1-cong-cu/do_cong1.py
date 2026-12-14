"""Đo luật cổng 1 (UTQ-01, spec 45 của công cụ BA tạo sinh; trước 15/12 là spec 44) trên 415 ca UT đã gán nhãn (WS3).

Gọi đúng hàm của công cụ, không chép lại luật. Chạy từ gốc repo nhóm, bằng Python của bản checkout công cụ có spec 45:

  <checkout>/.venv/bin/python -B work/WS1-hoang/cong1-cong-cu/do_cong1.py <checkout>

Luật được chọn SAU khi đã xem nhãn (quan sát), nên số dưới đây là đo trên chính dữ liệu dùng để chọn luật.
"""
import csv, glob, json, sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]).resolve() / "src"))
from masterba.models.payloads import TestSpecContent  # noqa: E402
from masterba.quality.ut_gate import acceptance_targets, lint_acceptance_targets  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
lab = {(r["thi_nghiem"], r["feature"], r["test_id"]): r["nhan"]
       for r in csv.DictReader(open(ROOT / "work/WS3-thuyanh/ut_codes.csv", encoding="utf-8-sig"))}
flag, feats = {}, Counter()
for exp in ("Aplus", "Aplus2"):
    for f in sorted(glob.glob(str(ROOT / f"results/{exp}/masterba/*/json/test_ut/DOC-TEST_UT-*.json"))):
        feat = f.split("/masterba/")[1].split("/")[0]
        content = TestSpecContent.model_validate(json.load(open(f))["content"])
        targets = acceptance_targets((ROOT / f"results/{exp}/intake/{feat}.md").read_text(encoding="utf-8"))
        hit = {x.ref for x in lint_acceptance_targets(content, targets)}
        for it in content.items:
            flag[(exp, feat, it.test_id)] = it.test_id in hit
missing = set(lab) - set(flag)
if missing:
    raise SystemExit(f"thiếu {len(missing)} ca có nhãn")
t = Counter((flag[k], lab[k] == "khong_kiem_duoc") for k in lab)
fp = Counter(k[1] for k in lab if flag[k] and lab[k] != "khong_kiem_duoc")
kk = t[(True, True)] + t[(False, True)]
L = ["# Cổng 1 (UTQ-01) trên 415 ca UT đã gán nhãn", "",
     "Sinh bởi `do_cong1.py`. Luật chọn sau khi xem nhãn: đây là đo trên dữ liệu chọn luật, không phải đánh giá độc lập.", "",
     "| | Nhãn `khong_kiem_duoc` | Nhãn khác |", "|---|---|---|",
     f"| UTQ-01 báo | {t[(True, True)]} | {t[(True, False)]} |",
     f"| Không báo | {t[(False, True)]} | {t[(False, False)]} |", "",
     f"- Bắt được {t[(True, True)]}/{kk} ca `khong_kiem_duoc`; trong {t[(True, True)] + t[(True, False)]} ca bị báo có {t[(True, False)]} ca nhãn khác.",
     "- Ca nhãn khác bị báo theo feature: " + ", ".join(f"{f} {n}" for f, n in fp.most_common()) + "."]
(HERE / "cong1_ket_qua.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
