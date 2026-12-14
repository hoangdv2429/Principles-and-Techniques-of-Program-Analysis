#!/usr/bin/env python3
"""BG-10: chọn ca tiêu biểu cho gói gửi P1, theo quy tắc Hào duyệt 12/12/2026 (commit 8bfcb8e,
work/WS4-hao/pilot/README.md, mục "Quy tắc chọn ca"). Script chỉ dùng quy tắc đó.

Ba lệnh, chạy từ gốc repo:
  python3 -B work/WS4-hao/pilot/chon_ca.py gia  --ra <thư mục>   # sinh bảng từng cặp GIẢ (thử script)
  python3 -B work/WS4-hao/pilot/chon_ca.py bang --ra <cap.tsv>   # dựng bảng từng cặp từ receipt BG-09
  python3 -B work/WS4-hao/pilot/chon_ca.py chon --vao <cap.tsv> --ra <thư mục>

Bảng từng cặp (cap.tsv), mỗi dòng một cặp instance:
  instance_id  project  kc_ngoai_control  kc_ngoai_gates  canh_bao_g4_gates  canh_bao_gia_hop_dong
  - kc_ngoai_*: 1/0, KC_ngoài cuối của nhánh (giao thức BG-08 mục 6).
  - canh_bao_g4_gates: 1/0, candidate cuối của gates còn ít nhất một mutant sống trong S_i.
  - canh_bao_gia_hop_dong: 1/0/NA, cảnh báo giả theo hợp đồng scenario (định nghĩa 2, nhãn Việt duyệt).
    NA khi chưa có nhãn.

Không gọi model, không chạy benchmark; chỉ đọc file trong repo.
"""
import argparse
import csv
import hashlib
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
XN = ROOT / "work/WS6-viet/xac_nhan"
MACHINE = ROOT / "work/WS1-hoang/bg09-may-chinh/runs"
EXCLUDED = {"algorand-sdk/features/unit/v2algodclient_responses.feature:55",
            "algorand-sdk/features/unit/v2algodclient_responses.feature:95"}
COLS = ["instance_id", "project", "kc_ngoai_control", "kc_ngoai_gates",
        "canh_bao_g4_gates", "canh_bao_gia_hop_dong"]

NHOM = [
    ("N1", "gates đạt KC_ngoài, control không", "cổng giúp"),
    ("N2", "control đạt KC_ngoài, gates không", "cổng không giúp hoặc làm hại"),
    ("N3", "cả hai không đạt KC_ngoài, gates còn cảnh báo cổng 4",
     "cổng báo đúng nhưng sửa chưa được"),
    ("N4", "cảnh báo giả của cổng 4 theo hợp đồng scenario (giao thức BG-08 mục 5, định nghĩa 2; "
           "nhãn Việt đã duyệt)", "cái giá của cổng 4"),
]


def die(msg):
    sys.exit("LỖI: " + msg)


def khoa(instance_id):
    """Khoá chọn ca: SHA256("BG10|<instance_id>"), lấy nhỏ nhất."""
    return hashlib.sha256(f"BG10|{instance_id}".encode()).hexdigest()


def thuoc_nhom(r):
    c, g = r["kc_ngoai_control"], r["kc_ngoai_gates"]
    out = []
    if g == 1 and c == 0:
        out.append("N1")
    if c == 1 and g == 0:
        out.append("N2")
    if c == 0 and g == 0 and r["canh_bao_g4_gates"] == 1:
        out.append("N3")
    if r["canh_bao_gia_hop_dong"] == 1:
        out.append("N4")
    return out


def doc_bang(path):
    rows = []
    with open(path, newline="") as f:
        rd = csv.DictReader(f, delimiter="\t")
        if rd.fieldnames != COLS:
            die(f"cột của {path} phải là {COLS}")
        for r in rd:
            for k in COLS[2:5]:
                if r[k] not in {"0", "1"}:
                    die(f"{r['instance_id']}: {k}={r[k]!r} phải là 0/1")
                r[k] = int(r[k])
            if r["canh_bao_gia_hop_dong"] not in {"0", "1", "NA"}:
                die(f"{r['instance_id']}: canh_bao_gia_hop_dong phải là 0/1/NA")
            v = r["canh_bao_gia_hop_dong"]
            r["canh_bao_gia_hop_dong"] = None if v == "NA" else int(v)
            rows.append(r)
    ids = [r["instance_id"] for r in rows]
    if len(ids) != len(set(ids)):
        die("instance_id trùng")
    return rows


def ghi_bang(rows, path):
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(COLS)
        for r in sorted(rows, key=lambda r: r["instance_id"]):
            w.writerow([r["instance_id"], r["project"], r["kc_ngoai_control"], r["kc_ngoai_gates"],
                        r["canh_bao_g4_gates"],
                        "NA" if r["canh_bao_gia_hop_dong"] is None else r["canh_bao_gia_hop_dong"]])


def chon(rows):
    da_duyet = sum(r["canh_bao_gia_hop_dong"] is not None for r in rows)
    co_nhan = da_duyet > 0
    ket = []
    for ma, dk, y in NHOM:
        thanh_vien = sorted((r["instance_id"] for r in rows if ma in thuoc_nhom(r)), key=khoa)
        muc = {"nhom": ma, "dieu_kien": dk, "cho_p1_thay": y, "so_ca": len(thanh_vien),
               "ca_chon": thanh_vien[0] if thanh_vien else None,
               "khoa_sha256": khoa(thanh_vien[0]) if thanh_vien else None}
        if ma == "N4" and not co_nhan:
            muc["so_ca"] = None
            muc["ghi_chu"] = "chưa có nhãn hợp đồng scenario được duyệt: không xác định được nhóm"
        elif ma == "N4" and da_duyet < len(rows):
            # Nhãn chưa đủ (review Việt #85): không đọc số đếm thành tổng số cảnh báo giả.
            muc["ghi_chu"] = (f"nhãn chưa đủ: {da_duyet} cặp đã duyệt, {len(rows) - da_duyet} chưa duyệt; "
                              "số ca chỉ đếm trên cặp đã duyệt")
        elif not thanh_vien:
            muc["ghi_chu"] = "không có ca"
        ket.append(muc)
    return ket


def lenh_chon(a):
    rows = doc_bang(a.vao)
    ket = chon(rows)
    out = Path(a.ra)
    out.mkdir(parents=True, exist_ok=True)
    tom = {"nguon": str(a.vao), "nguon_sha256": hashlib.sha256(Path(a.vao).read_bytes()).hexdigest(),
           "so_cap": len(rows), "quy_tac": "work/WS4-hao/pilot/README.md (commit 8bfcb8e)", "nhom": ket}
    (out / "chon_ca.json").write_text(json.dumps(tom, ensure_ascii=False, indent=2) + "\n")
    lines = [f"Số cặp: {len(rows)}", "", "| Nhóm | Điều kiện | Số ca trong nhóm | Ca minh hoạ |", "|---|---|---:|---|"]
    for m in ket:
        so = "NA" if m["so_ca"] is None else m["so_ca"]
        ca = f"`{m['ca_chon']}`" if m["ca_chon"] else m.get("ghi_chu", "không có ca")
        if m["so_ca"] is None:
            ca = m["ghi_chu"]
        elif m["ca_chon"] and m.get("ghi_chu"):
            ca += f" ({m['ghi_chu']})"
        lines.append(f"| {m['nhom']} | {m['dieu_kien']} | {so} | {ca} |")
    (out / "chon_ca.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


def lenh_gia(a):
    """Bảng giả cùng định dạng: id giả, giá trị ngẫu nhiên có seed. Không đọc kết quả thật."""
    rng = random.Random(20261214)
    rows = []
    for p, n in (("proj-a", 20), ("proj-b", 18)):
        for k in range(n):
            rows.append({"instance_id": f"{p}/features/gia_{k % 6}.feature:{10 + k}", "project": p,
                         "kc_ngoai_control": rng.randint(0, 1), "kc_ngoai_gates": rng.randint(0, 1),
                         "canh_bao_g4_gates": rng.randint(0, 1),
                         "canh_bao_gia_hop_dong": rng.choice([0, 0, 1, None])})
    out = Path(a.ra)
    out.mkdir(parents=True, exist_ok=True)
    ghi_bang(rows, out / "cap_gia.tsv")
    # Trường hợp biên: không có nhãn hợp đồng, và một nhóm rỗng (không cặp nào thuộc N2).
    for r in rows:
        r["canh_bao_gia_hop_dong"] = None
        if r["kc_ngoai_control"] == 1:
            r["kc_ngoai_gates"] = 1
    ghi_bang(rows, out / "cap_gia_bien.tsv")
    print(f"đã ghi {out/'cap_gia.tsv'} và {out/'cap_gia_bien.tsv'}")


def rows_jsonl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def lenh_bang(a):
    """Dựng bảng từng cặp từ receipt full pool của máy chính (cùng nguồn với ket_qua.md mục 6)."""
    pools = {r["instance_id"]: set(r["mutant_ids"]) for r in rows_jsonl(XN / "effective_pools.jsonl")}
    sample = {r["instance_id"]: set(r["mutant_ids"])
              for r in json.loads((XN / "mutant_sample.json").read_text())["rows"]}
    ids = [i for i in (XN / "heldout.ids").read_text().split() if i not in EXCLUDED]
    if len(ids) != 38:
        die(f"mẫu phân tích phải 38 cặp, có {len(ids)}")
    cap = {i: {"instance_id": i, "project": i.split("/")[0], "canh_bao_gia_hop_dong": None} for i in ids}
    for run in sorted(MACHINE.glob("BG09-*-final-*")):
        arm = "gates" if "-gates-final-" in run.name else "control"
        ir = rows_jsonl(run / "instances.jsonl")
        mr = rows_jsonl(run / "mutation.jsonl")
        for r in ir:
            i = r["instance_id"]
            if i not in cap:
                continue
            if f"kc_ngoai_{arm}" in cap[i]:
                die(f"{i} {arm} trùng")
            oc = {v["mutant_id"]: v["outcome"] for v in mr if v["instance_id"] == i}
            if r["passed"]:
                if set(oc) != pools[i] or not set(oc.values()) <= {"passed", "failed"}:
                    die(f"{i} {arm}: outcome không đủ hoặc không xác định")
                kc = all(oc[m] == "failed" for m in pools[i] - sample[i])
                canh_bao = any(oc[m] == "passed" for m in sample[i])
            else:
                kc, canh_bao = False, False
            cap[i][f"kc_ngoai_{arm}"] = int(kc)
            if arm == "gates":
                cap[i]["canh_bao_g4_gates"] = int(canh_bao)
    thieu = [i for i, r in cap.items() if not {"kc_ngoai_control", "kc_ngoai_gates"} <= set(r)]
    if thieu:
        die(f"thiếu kết quả: {thieu}")
    Path(a.ra).parent.mkdir(parents=True, exist_ok=True)
    ghi_bang(cap.values(), a.ra)
    print(f"đã ghi {a.ra}: {len(cap)} cặp")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="lenh", required=True)
    g = sub.add_parser("gia"); g.add_argument("--ra", required=True); g.set_defaults(f=lenh_gia)
    b = sub.add_parser("bang"); b.add_argument("--ra", required=True); b.set_defaults(f=lenh_bang)
    c = sub.add_parser("chon"); c.add_argument("--vao", required=True); c.add_argument("--ra", required=True)
    c.set_defaults(f=lenh_chon)
    a = ap.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
