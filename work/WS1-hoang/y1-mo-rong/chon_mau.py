"""Chọn mẫu cho nghiên cứu ý kiến 1 mở rộng (giao_thuc.md mục 2). Chạy một lần, trước khi sinh test.

Khác E2 cũ (tools/e2/select.py): KHÔNG lấy điều kiện "test B pass cả 2 lượt" và "test B diệt mutant",
vì hai điều kiện đó làm prompt cũ bắt sẵn gần hết lỗi (trần). Giữ các điều kiện còn lại:
  - instance thuộc E1 (python-docx, algorand-sdk);
  - mutant trong pool của benchmark với gold_outcome = killed;
  - mutant nằm trọn trong phần code bị che ở view TH (phần B thấy, A không thấy);
  - mutant áp được theo byte trên view B thật (thử tối đa 10 mutant đầu theo thứ tự ngẫu nhiên).
Mỗi instance rút 2 mutant khác nhau theo thứ tự ngẫu nhiên: mutant_1 dùng cho lượt chính, mutant_2 chỉ dùng
nếu quy tắc ở giao_thuc.md mục 4 cho phép. Rút cả hai ngay bây giờ để không chọn sau khi thấy kết quả.
Chọn lô thử (pilot): 20 instance, phân tầng theo project (python-docx 13, algorand-sdk 7).

Dùng (máy chính, cần môi trường req2test):  source ~/work/env.sh; python3 -B chon_mau.py
Ghi: mutants_1.json, mutants_2.json, sample.tsv, pilot.ids, tasks/<project>.tasks.jsonl
"""
import collections
import glob
import importlib.util
import json
import os
import random
import shutil
import sys
import tempfile
from pathlib import Path

SEED = 20261128
N_PILOT = {"python-docx": 13, "algorand-sdk": 7}
HERE = Path(__file__).resolve().parent
E1 = Path.home() / "work/results/E1"

_s = importlib.util.spec_from_file_location("e2sel", Path.home() / "work/tools/e2/select.py")
S = importlib.util.module_from_spec(_s)
_s.loader.exec_module(S)  # dùng lại zjson, inst, hidden_lines, viewb của tools/e2/select.py (không sửa file đó)
viewb = S.viewb


def applies(proj, iid, m, tmp):
    d = tmp / f"chk-{m['id']}"
    try:
        viewb.materialize_b(proj, "th", iid, d)
        viewb.apply_mutant(d, m)
        return True
    except Exception as e:  # noqa: BLE001
        print(f"  bỏ {iid} {m['id']}: {e}", file=sys.stderr)
        return False
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main():
    rng = random.Random(SEED)
    e1 = S.inst("E1-B")  # chỉ để lấy danh sách instance của E1; không dùng kết quả pass/diệt
    tmp = Path(tempfile.mkdtemp(prefix="y1mr-"))
    rows = []
    try:
        for proj in ("python-docx", "algorand-sdk"):
            kit = f"{S.KITS}/{proj}/1.1/mutation"
            mani = {m["id"]: m for m in S.zjson(f"{kit}/manifest.json.zst")["mutants"]}
            pool = collections.defaultdict(list)
            for r in S.zjson(f"{kit}/pools.jsonl.zst", lines=True):
                if r["gold_outcome"] == "killed" and r["mutant_id"] in mani:
                    pool[r["item_id"]].append(r["mutant_id"])
            for iid in sorted(i for i in e1 if i.startswith(proj + "/")):
                hid = S.hidden_lines(proj, iid, tmp)
                ms = sorted(m for m in pool[iid]
                            if mani[m]["start_line"] in hid.get(mani[m]["file"], ())
                            and mani[m]["end_line"] in hid.get(mani[m]["file"], ()))
                if not ms:
                    continue
                rng.shuffle(ms)
                got = []
                for mid in ms[:10]:  # thử tối đa 10 mutant đầu theo thứ tự ngẫu nhiên, lấy 2 cái đầu áp được
                    if len(got) == 2:
                        break
                    if applies(proj, iid, mani[mid], tmp):
                        got.append(mani[mid])
                if got:
                    rows.append((proj, iid, got, len(ms)))
                    print(f"  {iid}: {len(ms)} mutant hợp lệ, chọn {[m['id'] for m in got]}", file=sys.stderr)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    json.dump({iid: g[0] for _, iid, g, _ in rows}, open(HERE / "mutants_1.json", "w"), indent=1, ensure_ascii=False)
    json.dump({iid: g[1] for _, iid, g, _ in rows if len(g) > 1}, open(HERE / "mutants_2.json", "w"),
              indent=1, ensure_ascii=False)
    with open(HERE / "sample.tsv", "w") as o:
        o.write("instance_id\tproject\tfeature\tmutant_1\top_1\tfile_1\tline_1\tmutant_2\top_2\tn_valid_mutants\n")
        for proj, iid, g, nv in rows:
            m2 = g[1] if len(g) > 1 else {"id": "", "operator": ""}
            o.write("\t".join(map(str, [iid, proj, iid.rsplit(":", 1)[0], g[0]["id"], g[0]["operator"], g[0]["file"],
                                        g[0]["start_line"], m2["id"], m2["operator"], nv])) + "\n")
    pilot = []
    for proj, n in N_PILOT.items():
        ids = sorted(iid for p, iid, _, _ in rows if p == proj)
        pilot += sorted(rng.sample(ids, n))
    (HERE / "pilot.ids").write_text("\n".join(pilot) + "\n")
    os.makedirs(HERE / "tasks", exist_ok=True)
    ids = {iid for _, iid, _, _ in rows}
    for proj in ("python-docx", "algorand-sdk"):
        n = 0
        with open(HERE / f"tasks/{proj}.tasks.jsonl", "w") as o:
            for tf in sorted(glob.glob(f"{E1}/inputs/chunks/{proj}-*.B.tasks.jsonl")):
                for line in open(tf):
                    if json.loads(line)["instance_id"] in ids:
                        o.write(line)
                        n += 1
        print(f"{proj}: {sum(p == proj for p, _, _, _ in rows)} instance, {n} task", file=sys.stderr)
    print(f"tổng {len(rows)} instance; có mutant_2: {sum(len(g) > 1 for _, _, g, _ in rows)}; pilot {len(pilot)}")


if __name__ == "__main__":
    main()
