"""Test chạy đạt mà bỏ sót lỗi cài khi agent thấy code có lỗi (dữ liệu của ../y1-mo-rong).

Phân tích làm SAU khi xem số, ngoài giao thức của y1-mo-rong: chỉ mô tả, không kiểm định.
Chỉ đọc kết quả chấm đã lưu; không gọi model, không chấm lại. Thư viện chuẩn của Python 3.

  python3 -I -B work/WS1-hoang/ne-loi/dem_ne_loi.py           # ghi ket_qua.json, ca_bo_sot.csv
  python3 -I -B work/WS1-hoang/ne-loi/dem_ne_loi.py --check   # chỉ so với hai tệp đã lưu và kiểm trích dẫn trong binh_luan.csv

Đơn vị: cặp (đợt, instance) với đúng mutant đã cài, như y1-mo-rong (320 cặp từ 173 instance).
  bat     test đạt trên code đúng và diệt mutant đã cài (= M1 của giao thức)
  bo_sot  test đạt trên code đúng nhưng mutant đã cài còn sống
  truot   test trượt trên code đúng
Mốc so 1: test nhánh B của E1 (hai lượt, cùng instance, agent thấy code ĐÚNG) với đúng mutant đó.
Mốc so 2: cùng instance, cùng prompt, hai đợt cài hai mutant khác nhau; mỗi test được xét với mutant ĐANG cài trong code agent thấy
và với mutant của đợt kia, KHÔNG cài lúc đó.
Dừng nếu số không khớp ../y1-mo-rong/ket_qua.txt.
"""
import csv
import io
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
Y1 = HERE.parent / "y1-mo-rong"
MUTF = {"thu": "mutants_1.json", "chinh": "mutants_1.json", "m2": "mutants_2.json"}
NHANH = ("E2o", "E2p")


def jl(f):
    with open(f, encoding="utf-8") as h:
        return [json.loads(x) for x in h if x.strip()]


def doc(thu_muc):
    """-> {instance: đạt trên code đúng}, {instance: {mutant: outcome}}"""
    dat, mut = {}, defaultdict(dict)
    for d in thu_muc:
        for r in jl(d / "instances.jsonl"):
            if r["instance_id"] in dat:
                raise SystemExit(f"trùng instance {r['instance_id']} ở {d}")
            dat[r["instance_id"]] = r["outcome"] == "pass"
        for f in sorted((d / "mutation").glob("w*.jsonl")):
            for r in jl(f):
                mut[r["instance_id"]][r["mutant_id"]] = r["outcome"]
    return dat, mut


def xet(dat, mut, mid, o_dau):
    """Một test với một mutant: trượt trên code đúng, bắt được, hay đạt mà bỏ sót."""
    o = mut.get(mid)
    if dat and o not in ("failed", "passed"):
        raise SystemExit(f"{o_dau}: outcome của mutant {mid} là {o!r}")
    return "truot" if not dat else "bat" if o == "failed" else "bo_sot"


def tinh():
    cai = {dot: json.loads((Y1 / f).read_text(encoding="utf-8")) for dot, f in MUTF.items()}
    kq, kho = {}, {}
    for nh in NHANH:
        for dot in MUTF:
            dat, mut = doc(sorted(Y1.glob(f"runs/Y1MR-{dot}-{nh}-*/*/th")))
            for i, ok in dat.items():
                kho[nh, dot, i] = (ok, mut[i])
                kq[nh, dot, i] = xet(ok, mut[i], cai[dot][i]["id"], f"{nh} {dot} {i}")
    cap = sorted({(d, i) for _, d, i in kq})
    if any((nh, *c) not in kq for nh in NHANH for c in cap):
        raise SystemExit("có cặp thiếu một nhánh")
    tong = {nh: dict(Counter(kq[(nh, *c)] for c in cap)) for nh in NHANH}
    t = (Y1 / "ket_qua.txt").read_text(encoding="utf-8")
    m1 = [int(x) for x in re.search(r"M1: E2o (\d+)/320 · E2p (\d+)/320", t).groups()]
    qua = [int(re.search(rf"- {nh}: đạt trên code đúng (\d+)/320", t).group(1)) for nh in NHANH]
    for nh, m, q in zip(NHANH, m1, qua):
        if len(cap) != 320 or tong[nh]["bat"] != m or tong[nh]["bat"] + tong[nh]["bo_sot"] != q:
            raise SystemExit(f"{nh}: {tong[nh]} không khớp ket_qua.txt (M1 {m}, đạt {q})")

    b = [doc(sorted((ROOT / "results" / e / "runs").glob(f"{e}-B-*/*/th"))) for e in ("E1", "E1r2")]

    def b_bat(k, c):
        dat, mut = b[k]
        return bool(dat[c[1]]) and mut[c[1]].get(cai[c[0]][c[1]]["id"]) == "failed"

    code_dung = [dict(Counter(xet(bool(dat[i]), mut[i], cai[d][i]["id"], f"E1 B {d} {i}") for d, i in cap)) for dat, mut in b]
    hai_dot = [(d, i) for d, i in cap if d != "m2" and ("m2", i) in set(cap)]
    cung = {}
    for nh in NHANH:
        dem = {"dang_cai": Counter(), "khong_cai": Counter()}
        for d, i in hai_dot:
            for test, kia in ((d, "m2"), ("m2", d)):
                ok, mu = kho[nh, test, i]
                dem["dang_cai"][xet(ok, mu, cai[test][i]["id"], f"{nh} {test} {i}")] += 1
                dem["khong_cai"][xet(ok, mu, cai[kia][i]["id"], f"{nh} {test} {i}")] += 1
        cung[nh] = {k: dict(v) for k, v in dem.items()}
    moc = [c for c in cap if b_bat(0, c) and b_bat(1, c)]
    ra = {
        "n_cap": len(cap), "n_instance": len({i for _, i in cap}),
        "E2o": tong["E2o"], "E2p": tong["E2p"],
        "E1_B_code_dung": code_dung,
        "cung_instance_hai_dot": {"n_instance": len(hai_dot), "n_luot": 2 * len(hai_dot), **cung},
        "B_code_dung_bat": [sum(b_bat(k, c) for c in cap) for k in (0, 1)],
        "ca_hai_luot_B_bat": {"n": len(moc), **{nh: dict(Counter(kq[(nh, *c)] for c in moc)) for nh in NHANH},
                              "theo_du_an": {p: {"n": sum(c[1].startswith(p) for c in moc), **{nh: dict(Counter(
                                  kq[(nh, *c)] for c in moc if c[1].startswith(p))) for nh in NHANH}} for p in ("python-docx", "algorand-sdk")}},
    }
    sot = [c for c in moc if kq[("E2o", *c)] == "bo_sot"]
    ra["ca_hai_luot_B_bat"]["E2o_bo_sot_thi_E2p"] = dict(Counter(kq[("E2p", *c)] for c in sot))
    ra["ca_hai_luot_B_bat"]["E2o_bo_sot_instance_feature"] = [len({i for _, i in sot}), len({i.rsplit(":", 1)[0] for _, i in sot})]
    dong = [["dot", "instance_id", "toan_tu", "file", "dong", "goc", "sau_khi_cai", "B_E1_bat", "B_E1r2_bat", "E2p"]]
    for c in cap:
        if kq[("E2o", *c)] == "bo_sot":
            m = cai[c[0]][c[1]]
            dong.append([c[0], c[1], m["operator"], m["file"], m["start_line"], m["original"], m["mutated"], int(b_bat(0, c)), int(b_bat(1, c)), kq[("E2p", *c)]])
    return ra, dong


def kiem_trich():
    """Mỗi trích dẫn trong binh_luan.csv phải có nguyên văn (bỏ khác biệt xuống dòng và dấu chú thích) trong test đã nộp."""
    def gon(t):
        return re.sub(r"[\s/*#]+", " ", t)
    loi, dem = [], Counter()
    sot = {(r["dot"], r["instance_id"]) for r in csv.DictReader(open(HERE / "ca_bo_sot.csv", encoding="utf-8"))}
    for r in csv.DictReader(open(HERE / "binh_luan.csv", encoding="utf-8")):
        k = (r["dot"], r["instance_id"])
        code = [gon("\n".join(f.get("code", "") for f in p.get("produced_files") or [])) for d in Y1.glob(f"runs/Y1MR-{k[0]}-E2o-*/*/th")
                for p in jl(d / "predictions.norm.jsonl") if p["instance_id"] == k[1]]
        if len(code) != 1 or gon(r["trich_nguyen_van"]).strip() not in code[0]:
            loi.append(f"{k}: trích dẫn không có trong test")
        if k not in sot:
            loi.append(f"{k}: không phải ca bỏ sót của E2o")
        dem[r["nhan_de_xuat"]] += 1
    return loi, dem


def main():
    ra, dong = tinh()
    js = json.dumps(ra, ensure_ascii=False, indent=1) + "\n"
    buf = io.StringIO()
    csv.writer(buf, lineterminator="\n").writerows(dong)
    kiem = "--check" in sys.argv
    for ten, t in (("ket_qua.json", js), ("ca_bo_sot.csv", buf.getvalue())):
        f = HERE / ten
        if kiem:
            if not f.exists() or f.read_text(encoding="utf-8") != t:
                raise SystemExit(f"{ten} khác số vừa tính")
        else:
            f.write_text(t, encoding="utf-8")
    print(js)
    if (HERE / "binh_luan.csv").exists():
        loi, dem = kiem_trich()
        print("binh_luan.csv:", dict(dem))
        if loi:
            raise SystemExit("\n".join(loi))
    print("Đạt." if kiem else "Đã ghi ket_qua.json, ca_bo_sot.csv.")


if __name__ == "__main__":
    main()
