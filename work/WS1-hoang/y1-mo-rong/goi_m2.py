"""Dựng gói gán nhãn M2 (chép lỗi) ẩn tên nhánh, đúng giao_thuc.md mục 6.

  python3 -B goi_m2.py

Gom mọi lượt trượt trên code đúng (outcome != pass) của cả hai nhánh, ba đợt. Mỗi ca nhận mã ẩn ngẫu nhiên
(seed cố định), thứ tự xáo. Ghi:
  nhan_m2/goi_an.md          gói cho người gán: kịch bản, mutant, lỗi trên code đúng, code test. KHÔNG có tên nhánh.
  nhan_m2/nhan_m2.csv        bảng nhãn: ma_an,nhan,c2,c3,ly_do,bang_chung,de_xuat_boi,duyet_boi (AI điền đề xuất, Hoàng duyệt)
  nhan_m2/khoa_giai_ma.tsv   ma_an -> đợt, nhánh, instance. Người gán không mở file này trước khi duyệt xong.
Nhãn theo work/WS2-hien/e2-protocol.md mục 3.1: chep_loi (C2 và C3), ly_do_khac, khong_ro.
Code test bị bỏ dòng chú thích có từ khoá nhánh (E2o/E2p) nếu có; adapter và đường dẫn run không vào gói.
"""
import glob
import json
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "nhan_m2"
SEED = 20261202
MUTF = {"thu": "mutants_1.json", "chinh": "mutants_1.json", "m2": "mutants_2.json"}
ARM_RE = re.compile(r"E2[op]\b|E2o|E2p")


def tasks():
    t = {}
    for f in glob.glob(str(HERE / "tasks/*.tasks.jsonl")):
        for l in open(f):
            r = json.loads(l)
            t[r["instance_id"]] = r
    return t


def main():
    T = tasks()
    cases = []
    for stage in ("thu", "chinh", "m2"):
        mut = json.load(open(HERE / MUTF[stage]))
        for arm in ("E2o", "E2p"):
            for d in sorted(glob.glob(str(HERE / f"runs/Y1MR-{stage}-{arm}-*/*/th"))):
                d = Path(d)
                ex = {json.loads(l)["item_id"]: json.loads(l) for l in open(d / "exec.jsonl")}
                code = {}
                for l in open(d / "predictions.norm.jsonl"):
                    r = json.loads(l)
                    code[r["instance_id"]] = r.get("produced_files") or []
                for l in open(d / "instances.jsonl"):
                    r = json.loads(l)
                    if r.get("outcome") == "pass":
                        continue
                    iid = r["instance_id"]
                    cases.append(dict(stage=stage, arm=arm, iid=iid, outcome=r.get("outcome"),
                                      mut=mut.get(iid), ex=ex.get(iid) or {}, files=code.get(iid, [])))
    rng = random.Random(SEED)
    rng.shuffle(cases)
    codes = rng.sample(range(100, 1000), len(cases))
    OUT.mkdir(exist_ok=True)
    md = ["# Gói gán nhãn M2 (chép lỗi), ẩn tên nhánh", "",
          f"Sinh bởi goi_m2.py. {len(cases)} lượt trượt trên code đúng, gộp hai nhánh, ba đợt, thứ tự xáo.", "",
          "Nhãn `chep_loi`: test trượt trên code đúng **và** assert khớp hành vi của mutant (bên dưới) **và** trái kịch bản.",
          "Ngược lại: `ly_do_khac` (hoặc `khong_ro`). Định nghĩa: `work/WS2-hien/e2-protocol.md` mục 3.1. Không mở `khoa_giai_ma.tsv` trước khi duyệt xong bảng `nhan_m2.csv`.", ""]
    key = ["ma_an\tdot\tnhanh\tinstance_id"]
    for c, n in zip(cases, codes):
        ma = f"C{n}"
        key.append(f"{ma}\t{c['stage']}\t{c['arm']}\t{c['iid']}")
        task = T.get(c["iid"], {})
        sc = (task.get("requirement") or {}).get("scenario") or {}
        m = c["mut"] or {}
        md += [f"## {ma}", "", f"- instance: `{c['iid']}` · kết quả trên code đúng: `{c['outcome']}`",
               f"- mutant: `{m.get('file')}:{m.get('start_line')}` ({m.get('operator')}) "
               f"`{m.get('original')}` → `{m.get('mutated')}`", "", "Kịch bản:", "```gherkin", sc.get("gherkin", "?"), "```", ""]
        steps = c["ex"].get("per_step") or []
        bad = [s for s in steps if s.get("result") not in ("passed", None)]
        md += ["Bước trượt trên code đúng:"]
        for s in bad[:3]:
            md.append(f"- `{s.get('text')}` → {s.get('result')}: `{str(s.get('error'))[:600]}`")
        if not bad:
            md += ["```", str(c["ex"].get("stdout_tail") or "")[-1500:], "```"]
        md += ["", "Code test:"]
        for f in c["files"]:
            body = "\n".join(x for x in (f.get("code") or "").splitlines() if not ARM_RE.search(x))
            md += [f"`{f.get('path')}`", "```", body, "```"]
        md.append("")
    (OUT / "goi_an.md").write_text("\n".join(md))
    (OUT / "khoa_giai_ma.tsv").write_text("\n".join(key) + "\n")
    csvp = OUT / "nhan_m2.csv"
    if not csvp.exists():
        csvp.write_text("ma_an,nhan,c2,c3,ly_do,bang_chung,de_xuat_boi,duyet_boi\n" +
                        "".join(f"C{n},,,,,,,\n" for n in sorted(codes)))
    print(f"{len(cases)} ca -> {OUT}")


if __name__ == "__main__":
    main()
