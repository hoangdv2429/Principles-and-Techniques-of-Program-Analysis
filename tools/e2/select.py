"""Chọn mẫu E2 (B-buggy): instance + một mutant của benchmark cài vào view B.

python3 select.py OUT_DIR [--seed 20261121] [--n-docx 20] [--n-algo 10]

Instance hợp lệ: test nhánh B pass ở cả hai lượt E1 và E1r2 (oracle của B đúng khi code đúng).
Mutant hợp lệ cho instance: trong pool của benchmark cho instance đó với gold_outcome = killed (lỗi làm
sai điều kiện nghiệm thu của scenario), và test B của cả hai lượt đều diệt được (khi nhìn code đúng,
B bắt được lỗi này). Như vậy mốc của B là 100% bắt lỗi; E2 đo xem nhìn thấy code có lỗi thì còn bao nhiêu.
Mutant phải nằm trong phần code bị che ở view TH của instance (dòng của base bị overlay TH thay/xoá),
tức đúng phần B thấy còn A không thấy; bỏ lỗi ở hạ tầng chung (vd. opc/) vốn làm hỏng mọi scenario.
Mỗi file feature lấy tối đa 1 instance (nhiều cụm hơn). Kiểm tra mutant áp được trên view B thật.
Ghi OUT_DIR/mutants.json, OUT_DIR/Bbuggy.tasks.jsonl (task B gốc của E1), OUT_DIR/sample.tsv.
"""
import argparse, glob, json, os, random, shutil, subprocess, sys, tempfile, collections
from pathlib import Path

sys.path.insert(0, os.path.expanduser("~/work/tools/overnight"))
import viewb  # noqa: E402
import difflib  # noqa: E402

RUNS = os.path.expanduser("~/.req2test/runs")
KITS = os.path.expanduser("~/.req2test/kits")
E1 = os.path.expanduser("~/work/results/E1")


def zjson(path, lines=False):
    txt = subprocess.run(["zstd", "-dc", path], check=True, capture_output=True, text=True).stdout
    return [json.loads(l) for l in txt.splitlines() if l.strip()] if lines else json.loads(txt)


def inst(prefix):
    out = {}
    for f in glob.glob(f"{RUNS}/{prefix}-*/*/th/instances.jsonl"):
        for l in open(f):
            r = json.loads(l); out[r["instance_id"]] = r
    return out


def kills(prefix):
    out = {}
    for f in glob.glob(f"{RUNS}/{prefix}-*/*/th/mutation/w*.jsonl"):
        for l in open(f):
            r = json.loads(l); out[(r["instance_id"], r["mutant_id"])] = r["outcome"] == "failed"
    return out


def hidden_lines(proj, iid, tmp):
    """{file: tập số dòng (1-based) của base nằm trong phần bị che ở view TH}."""
    th, b = tmp / "th", tmp / "b"
    shutil.rmtree(th, ignore_errors=True); shutil.rmtree(b, ignore_errors=True)
    viewb._orig_materialize(proj, "th", iid, th)
    files, _ = viewb.overlay_files(proj, iid)
    viewb.extract_from_base(proj, files, b)
    out = {}
    for f in files:
        if not (b / f).exists():
            continue
        bl = (b / f).read_text(errors="replace").splitlines()
        tl = (th / f).read_text(errors="replace").splitlines() if (th / f).exists() else []
        hid = set()
        for op, i1, i2, _, _ in difflib.SequenceMatcher(None, bl, tl, autojunk=False).get_opcodes():
            if op in ("replace", "delete"):
                hid |= set(range(i1 + 1, i2 + 1))
        out[f] = hid
    shutil.rmtree(th, ignore_errors=True); shutil.rmtree(b, ignore_errors=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("--seed", type=int, default=20261121)
    ap.add_argument("--n-docx", type=int, default=20)
    ap.add_argument("--n-algo", type=int, default=10)
    a = ap.parse_args()
    b1, b2 = inst("E1-B"), inst("E1r2-B")
    k1, k2 = kills("E1-B"), kills("E1r2-B")
    rng = random.Random(a.seed)
    chosen, tmp = [], Path(tempfile.mkdtemp(prefix="e2sel-"))
    try:
        for proj, n in (("python-docx", a.n_docx), ("algorand-sdk", a.n_algo)):
            kit = f"{KITS}/{proj}/1.1/mutation"
            mani = {m["id"]: m for m in zjson(f"{kit}/manifest.json.zst")["mutants"]}
            pool = collections.defaultdict(list)
            for r in zjson(f"{kit}/pools.jsonl.zst", lines=True):
                if r["gold_outcome"] == "killed":
                    pool[r["item_id"]].append(r["mutant_id"])
            feats = collections.defaultdict(list)
            for iid in sorted(b1):
                if iid.startswith(proj + "/") and b1[iid]["passed"] and b2.get(iid, {}).get("passed"):
                    feats[iid.rsplit(":", 1)[0]].append(iid)
            order = sorted(feats); rng.shuffle(order)
            got = 0
            for f in order:
                if got == n:
                    break
                cands = feats[f][:]; rng.shuffle(cands)
                for iid in cands:
                    ms = sorted(m for m in pool[iid] if k1.get((iid, m)) and k2.get((iid, m)) and m in mani)
                    if not ms:
                        continue
                    hid = hidden_lines(proj, iid, tmp)
                    ms = [m for m in ms if mani[m]["start_line"] in hid.get(mani[m]["file"], ())
                          and mani[m]["end_line"] in hid.get(mani[m]["file"], ())]
                    if not ms:
                        continue
                    rng.shuffle(ms)
                    ok = None
                    for mid in ms[:5]:  # thử tối đa 5 mutant trên view B thật
                        d = tmp / f"v{len(chosen)}-{mid}"
                        try:
                            viewb.materialize_b(proj, "th", iid, d)
                            viewb.apply_mutant(d, mani[mid]); ok = mid
                        except Exception as e:  # noqa: BLE001
                            print(f"  bỏ {iid} {mid}: {e}", file=sys.stderr)
                        finally:
                            shutil.rmtree(d, ignore_errors=True)
                        if ok:
                            break
                    if ok:
                        chosen.append((proj, iid, mani[ok], len(ms)))
                        got += 1
                        print(f"  {proj} {iid} <- {mani[ok]['operator']} {mani[ok]['file']}:{mani[ok]['start_line']}"
                              f" ({len(ms)} mutant hợp lệ)", file=sys.stderr)
                        break
            if got < n:
                print(f"CẢNH BÁO: {proj} chỉ chọn được {got}/{n}", file=sys.stderr)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    os.makedirs(a.out, exist_ok=True)
    json.dump({iid: m for _, iid, m, _ in chosen}, open(f"{a.out}/mutants.json", "w"), indent=1, ensure_ascii=False)
    with open(f"{a.out}/sample.tsv", "w") as o:
        o.write("instance_id\tproject\tmutant_id\toperator\tfile\tline\toriginal\tmutated\tn_valid_mutants\n")
        for proj, iid, m, nv in chosen:
            o.write("\t".join(map(str, [iid, proj, m["id"], m["operator"], m["file"], m["start_line"],
                                        json.dumps(m["original"]), json.dumps(m["mutated"]), nv])) + "\n")
    ids, n = {iid for _, iid, _, _ in chosen}, 0
    with open(f"{a.out}/Bbuggy.tasks.jsonl", "w") as o:
        for tf in sorted(glob.glob(f"{E1}/inputs/chunks/*.B.tasks.jsonl")):
            for l in open(tf):
                if json.loads(l)["instance_id"] in ids:
                    o.write(l); n += 1
    print(f"{len(chosen)} instance, {n} task -> {a.out}")


if __name__ == "__main__":
    main()
