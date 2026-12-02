"""Thử sửa tự động context.table (quan sát sau kết quả, ghi trước khi chấm: README mục "Thử sửa tự động").

  python3 -B work/WS1-hoang/quan_sat/sua_context_table.py chon    chọn lượt, sửa, ghi ~/r2t-work/CT/pred/b<k>.jsonl
  python3 -B work/WS1-hoang/quan_sat/sua_context_table.py tinh    so trước/sau, ghi sua_context_table.md

Lượt được sửa: mọi lượt python-docx (mọi thí nghiệm) có code test gán `context.table = ...`, kể cả lượt đã đạt.
Phép sửa: thay mọi `context.table` (đúng từ) bằng `context.r2t_table` trong mọi file của lượt. Không sửa gì khác.
Chấm lại như cũ: req2test evaluate --metrics all. Lượt được gom thành lô sao cho mỗi lô không trùng instance.
"""
import glob, json, re, sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
H = Path.home()
CT = H / "r2t-work/CT"
ASSIGN = re.compile(r"\bcontext\.table\s*=(?!=)")
SUB = re.compile(r"\bcontext\.table\b")
Y1 = ROOT / "work/WS1-hoang/y1-mo-rong/runs"
YK = ROOT / "work/WS1-hoang/y-kien-1-2/runs"


def sources():
    """(nhóm, tên nguồn, thư mục th đã chấm). Prediction lấy từ predictions.norm.jsonl của chính lượt chấm
    (đã kiểm: trùng nội dung với prediction gốc ở E1-A-python-docx-c01, 21/21; E1r2 python-docx không còn file gốc)."""
    for e in ("E1", "E1r2"):
        for d in sorted(glob.glob(str(ROOT / f"results/{e}/runs/{e}-*-python-docx-c*"))):
            yield "E1", Path(d).name, Path(d) / "python-docx/th"
    for e, rid in (("Aplus", "Aplus-pilot"), ("Aplus2", "Aplus2"), ("Aplus2r2", "Aplus2r2")):
        yield "A+", rid, ROOT / f"results/{e}/runs/{rid}-python-docx/python-docx/th"
    for d in sorted(glob.glob(str(YK / "*-python-docx"))):
        yield "y-kien-1-2", Path(d).name, Path(d) / "python-docx/th"
    for d in sorted(glob.glob(str(Y1 / "Y1MR-*-python-docx"))):
        yield "y1-mo-rong", Path(d).name, Path(d) / "python-docx/th"


def chon():
    items = []
    for g, name, th in sources():
        for l in open(th / "predictions.norm.jsonl"):
            n = json.loads(l)
            fs = n.get("produced_files") or []
            if any(ASSIGN.search(f.get("code") or "") for f in fs):
                r2 = dict(instance_id=n["instance_id"], model_name_or_path=n["model_name_or_path"], view="th",
                          files=[dict(path=f["file_path"], content=SUB.sub("context.r2t_table", f.get("code") or "")) for f in fs])
                items.append((g, name, str(Path(th).relative_to(ROOT)), r2))
    batches = []
    for it in items:
        for b in batches:
            if it[3]["instance_id"] not in {x[3]["instance_id"] for x in b}:
                b.append(it); break
        else:
            batches.append([it])
    (CT / "pred").mkdir(parents=True, exist_ok=True)
    meta = []
    for k, b in enumerate(batches):
        with open(CT / f"pred/b{k:02d}.jsonl", "w") as f:
            for g, name, th, r in b:
                f.write(json.dumps(r) + "\n"); meta.append(dict(lo=f"b{k:02d}", nhom=g, nguon=name, th=th, iid=r["instance_id"]))
        (CT / f"pred/b{k:02d}.ids").write_text("\n".join(r["instance_id"] for *_, r in b) + "\n")
    json.dump(meta, open(CT / "meta.json", "w"), indent=0)  # chép vào runs/meta.json cùng kết quả chấm
    print(len(items), "lượt,", len(batches), "lô:", [len(b) for b in batches], Counter(i[0] for i in items))


def inst(th):
    return {json.loads(l)["instance_id"]: json.loads(l) for l in open(Path(th) / "instances.jsonl")}


def m1_outcomes(th, mut):
    o = {}
    for f in glob.glob(str(Path(th) / "mutation/w*.jsonl")):
        for l in open(f):
            try:
                r = json.loads(l)
            except ValueError:
                continue
            if mut.get(r.get("instance_id")) == r.get("mutant_id"):
                o.setdefault(r["instance_id"], set()).add(r.get("outcome"))
    return o


def tinh():
    meta = json.load(open(HERE / "runs/meta.json"))
    for m in meta:
        m["th"] = str(ROOT / m["th"])  # meta lưu đường dẫn tương đối với gốc repo
    new = {}
    for b in sorted({m["lo"] for m in meta}):
        th = HERE / f"runs/CT-{b}/python-docx/th"  # chép từ ~/.req2test/runs/CT-{b} sau khi chấm
        if not (th / "instances.jsonl").exists():
            raise SystemExit(f"CT-{b} chưa chấm xong")
        new[b] = (inst(th), th)
    exe = {}
    for b, (_, th) in new.items():
        for l in open(th / "exec.jsonl"):
            x = json.loads(l); exe[(b, x["item_id"])] = x
    Y1M = ROOT / "work/WS1-hoang/y1-mo-rong"
    MUT = {s_: {k: v["id"] for k, v in json.load(open(Y1M / f)).items()}
           for s_, f in (("thu", "mutants_1.json"), ("chinh", "mutants_1.json"), ("m2", "mutants_2.json"))}
    rows = []
    for m in meta:
        old = inst(m["th"])[m["iid"]]
        nw = new[m["lo"]][0][m["iid"]]
        r = dict(m, p0=old.get("outcome") == "pass", p1=nw.get("outcome") == "pass",
                 k0=bool(old.get("kill_complete")), k1=bool(nw.get("kill_complete")), o1=nw.get("outcome"))
        if m["nhom"] == "y1-mo-rong":
            st, arm = m["nguon"].split("-")[1:3]
            mu = MUT[st]
            r["arm"] = arm
            r["m10"] = r["p0"] and m1_outcomes(m["th"], mu).get(m["iid"]) == {"failed"}
            r["m11"] = r["p1"] and m1_outcomes(new[m["lo"]][1], mu).get(m["iid"]) == {"failed"}
        bad = [s_ for s_ in (exe.get((m["lo"], m["iid"])) or {}).get("per_step") or [] if s_.get("result") == "failed"]
        r["loi"] = (str(bad[0].get("error"))[:120] if bad else (r["o1"] or "")) if not r["p1"] else ""
        rows.append(r)
    tong = {}
    for g, name, th in sources():
        for v in inst(th).values():
            t = tong.setdefault(g, [0, 0, 0]); t[0] += 1; t[1] += v.get("outcome") == "pass"; t[2] += bool(v.get("kill_complete"))
    G = ["E1", "A+", "y-kien-1-2", "y1-mo-rong"]
    L = ["# Thử sửa tự động context.table: kết quả", "", "Sinh bởi `sua_context_table.py tinh`. Cách làm ghi trước ở README (commit 9648801, 17:55 02/12). Chỉ mô tả.", "",
         "## 1. 105 lượt được sửa", "", "| Nhóm | Lượt sửa | Pass trước → sau | KillComplete trước → sau | Trượt→đạt | trong đó KillComplete | Đạt→trượt |", "|---|---|---|---|---|---|---|"]
    def line(name, rs):
        up = [r for r in rs if r["p1"] and not r["p0"]]
        return (f"| {name} | {len(rs)} | {sum(r['p0'] for r in rs)} → {sum(r['p1'] for r in rs)} | {sum(r['k0'] for r in rs)} → {sum(r['k1'] for r in rs)} | "
                f"{len(up)} | {sum(r['k1'] for r in up)}/{len(up)} | {sum(r['p0'] and not r['p1'] for r in rs)} |")
    for g in G:
        L.append(line(g, [r for r in rows if r["nhom"] == g]))
    L.append(line("**Tổng**", rows))
    L += ["", "## 2. Cả nhóm thí nghiệm nếu thay 105 lượt bằng bản sửa (python-docx)", "",
          "| Nhóm | Lượt python-docx | Pass trước → sau | KillComplete trước → sau |", "|---|---|---|---|"]
    for g in G:
        rs = [r for r in rows if r["nhom"] == g]; n, p, k = tong[g]
        dp = sum(r["p1"] for r in rs) - sum(r["p0"] for r in rs); dk = sum(r["k1"] for r in rs) - sum(r["k0"] for r in rs)
        L.append(f"| {g} | {n} | {p}/{n} = {100*p/n:.1f}% → {p+dp}/{n} = {100*(p+dp)/n:.1f}% | {k}/{n} = {100*k/n:.1f}% → {k+dk}/{n} = {100*(k+dk)/n:.1f}% |")
    y = [r for r in rows if r["nhom"] == "y1-mo-rong"]
    L += ["", "## 3. y1-mo-rong: M1 (bắt lỗi cài) của các lượt sửa", "", "| Nhánh | Lượt sửa | M1 trước → sau |", "|---|---|---|"]
    for a in ("E2o", "E2p"):
        rs = [r for r in y if r["arm"] == a]
        L.append(f"| {a} | {len(rs)} | {sum(r['m10'] for r in rs)} → {sum(r['m11'] for r in rs)} |")
    still = [r for r in rows if not r["p1"]]
    L += ["", f"## 4. Vẫn trượt sau sửa ({len(still)})", "", "| Nhóm | Nguồn | instance | Bước trượt đầu |", "|---|---|---|---|"]
    L += [f"| {r['nhom']} | {r['nguon']} | `{r['iid']}` | {r['loi'].replace('|', '/')} |" for r in still]
    (HERE / "sua_context_table.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:30]))


if __name__ == "__main__":
    {"chon": chon, "tinh": tinh}[sys.argv[1]]()
