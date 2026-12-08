#!/usr/bin/env python3
"""Việc 3: đo đồng thuận giữa nhãn của Thuỳ Anh và nhãn mã hoá lại độc lập.

Đầu vào:
  - work/WS3-thuyanh/ut_codes.csv                          nhãn của Thuỳ Anh (chỉ lấy dòng đã có `duyet_boi`)
  - work/WS3-thuyanh/recode_sample.csv                     mẫu pilot (10 ca)
  - work/WS3-thuyanh/recode_sample_Aplus2.csv              mẫu A+ mẫu vừa (41 ca)
  - work/WS2-hien/ut_recode.csv                            pilot, Hiền mã hoá lại
  - work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv      Aplus2, anh Hoàng mã hoá lại thay Hiền (DECISIONS.md, 02/12)
  Hai file mã hoá lại cùng cột thi_nghiem,feature,test_id,nhan.
  - work/WS3-thuyanh/agreement_thong_nhat.csv  (nếu có) nhãn chốt sau khi bàn các ca lệch; script kiểm khớp với ut_codes.csv
Đầu ra:
  - work/WS3-thuyanh/agreement.md   tỷ lệ trùng, Cohen's kappa, bảng nhầm lẫn, bảng ca lệch:
                                    riêng pilot, riêng Aplus2 và gộp

Chạy từ thư mục gốc repo:  python3 work/WS3-thuyanh/agreement.py
Script dừng nếu thiếu file mã hoá lại, nếu file thiếu ca nào trong mẫu,
hoặc nếu một ca trong mẫu chưa được Thuỳ Anh duyệt.
"""
import csv
import random
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PARTS = [  # (mẫu, file mã hoá lại, người mã hoá lại, tiêu đề)
    ("recode_sample.csv", ROOT / "work/WS2-hien/ut_recode.csv", "Hiền", "Pilot (Aplus)"),
    ("recode_sample_Aplus2.csv", ROOT / "work/WS1-hoang/recode_Aplus2/ut_recode_Aplus2.csv", "anh Hoàng", "A+ mẫu vừa (Aplus2)"),
]
OUT = HERE / "agreement.md"
LABELS = ["lap_examples", "ca_bien", "ca_loi", "mau_thuan", "khong_kiem_duoc"]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def kappa(pairs):
    n = len(pairs)
    po = sum(a == b for a, b in pairs) / n
    ca, cb = Counter(a for a, _ in pairs), Counter(b for _, b in pairs)
    pe = sum(ca[k] * cb[k] for k in set(ca) | set(cb)) / (n * n)
    return po, pe, (po - pe) / (1 - pe) if pe < 1 else float("nan")


def boot_ci(pairs, n_boot=2000, seed=20261118):
    """KTC 95% bootstrap theo ca (lấy lại có hoàn lại), bỏ lần lấy mẫu có pe = 1."""
    rng = random.Random(seed)
    ks = []
    for _ in range(n_boot):
        _, pe, k = kappa([rng.choice(pairs) for _ in pairs])
        if pe < 1:
            ks.append(k)
    ks.sort()
    return ks[int(0.025 * len(ks))], ks[min(len(ks) - 1, int(0.975 * len(ks)))]


def section(title, items, codes, who):
    """items: list of (key, nhãn mã hoá lại, người mã hoá lại)."""
    pairs, diff = [], []
    for k, b, person in items:
        a = codes[k]["nhan"]
        pairs.append((a, b))
        if a != b:
            diff.append((k, a, b, person, codes[k]["ly_do"]))
    po, pe, kap = kappa(pairs)
    lo, hi = boot_ci(pairs)
    md = [f"## {title}", "",
          f"- Người mã hoá lại: {who}",
          f"- Số ca: {len(pairs)}",
          f"- Tỷ lệ trùng: {po:.1%} ({len(pairs) - len(diff)}/{len(pairs)})",
          f"- Đồng thuận do ngẫu nhiên (pe): {pe:.3f}",
          f"- Cohen's kappa: {kap:.3f} (KTC 95% bootstrap theo ca: [{lo:.2f}; {hi:.2f}])" if kap == kap else "- Cohen's kappa: không tính được (cả hai chỉ dùng một nhãn, pe = 1)",
          "", "Bảng nhầm lẫn (hàng: Thuỳ Anh, cột: người mã hoá lại):", "",
          "| | " + " | ".join(LABELS) + " |", "|---" * (len(LABELS) + 1) + "|"]
    cm = Counter(pairs)
    for a in LABELS:
        md.append(f"| {a} | " + " | ".join(str(cm[(a, b)]) for b in LABELS) + " |")
    md += ["", f"Các ca lệch ({len(diff)}):", ""]
    if diff:
        md += ["| thi_nghiem | feature | test_id | Thuỳ Anh | Mã hoá lại | Người mã hoá lại | Lý do của Thuỳ Anh |",
               "|---|---|---|---|---|---|---|"]
        md += [f"| {k[0]} | {k[1]} | {k[2]} | {a} | {b} | {p} | {ly.replace('|', '/')} |" for k, a, b, p, ly in diff]
    else:
        md.append("Không có.")
    return md + [""], (len(pairs), len(pairs) - len(diff), po, pe, kap, lo, hi)


def main():
    codes = {(r["thi_nghiem"], r["feature"], r["test_id"]): r for r in read(HERE / "ut_codes.csv")}
    # Kappa "trước thống nhất" phải dùng nhãn của Thuỳ Anh TRƯỚC khi bàn ca lệch. Nếu nhãn đã đổi sau thống nhất,
    # nhãn cũ lấy từ cột nhan_thuy_anh của agreement_thong_nhat.csv.
    res = HERE / "agreement_thong_nhat.csv"
    rs = read(res) if res.exists() else []
    codes_before = {k: dict(v) for k, v in codes.items()}
    for r in rs:
        k = (r["thi_nghiem"], r["feature"], r["test_id"])
        codes_before[k]["nhan"] = r["nhan_thuy_anh"]
        codes_before[k]["ly_do"] = r.get("ly_do_thuy_anh_truoc") or codes_before[k]["ly_do"]
    body, summary, allitems = [], [], []
    for sample, src, person, title in PARTS:
        if not src.exists():
            sys.exit(f"DỪNG: chưa có {src.relative_to(ROOT)}.")
        rec = {(r["thi_nghiem"], r["feature"], r["test_id"]): r["nhan"].strip() for r in read(src)}
        bad = sorted({v for v in rec.values() if v not in LABELS})
        if bad:
            sys.exit(f"DỪNG: {src.relative_to(ROOT)} có nhãn không có trong codebook: {bad}")
        keys = [(r["thi_nghiem"], r["feature"], r["test_id"]) for r in read(HERE / sample)]
        miss = [k for k in keys if k not in rec]
        extra = sorted(set(rec) - set(keys))
        unrev = [k for k in keys if not codes.get(k, {}).get("duyet_boi", "").strip()]
        if miss:
            sys.exit(f"DỪNG: {src.relative_to(ROOT)} thiếu {len(miss)} ca của {sample}, ví dụ {miss[0]}.")
        if extra:
            sys.exit(f"DỪNG: {src.relative_to(ROOT)} có {len(extra)} ca ngoài mẫu {sample}, ví dụ {extra[0]}.")
        if unrev:
            sys.exit(f"DỪNG: {len(unrev)} ca của {sample} chưa được Thuỳ Anh duyệt, ví dụ {unrev[0]}.")
        items = [(k, rec[k], person) for k in keys]
        allitems += items
        md, st = section(title, items, codes_before, f"{person} (`{src.relative_to(ROOT)}`)")
        body += md
        summary.append((title, person, *st))
    md, st = section("Gộp pilot và A+ mẫu vừa", allitems, codes_before, " và ".join(p for _, _, p, _ in PARTS))
    body += md
    summary.append(("Gộp", "cả hai", *st))
    head = ["# Đồng thuận mã hoá ca UT (Việc 3)", "",
            "Sinh bởi `agreement.py`. Nhãn của Thuỳ Anh trước thống nhất: `ut_codes.csv`, riêng 9 ca đã đổi sau thống nhất lấy nhãn cũ ở cột `nhan_thuy_anh` của `agreement_thong_nhat.csv` (mọi ca trong mẫu đều đã duyệt). "
            "Nhãn mã hoá lại: làm tay, độc lập, không xem `ut_codes.csv`. Pilot do Hiền làm; "
            "A+ mẫu vừa do anh Hoàng làm thay Hiền (ghi ở `DECISIONS.md`, 02/12).", "",
            "Giới hạn: nhãn của Thuỳ Anh do AI đề xuất rồi Thuỳ Anh duyệt, nên kappa đo đồng thuận giữa (AI + người duyệt) và người mã hoá tay. "
            "Anh Hoàng đã góp ý codebook ngày 23/11, nên phần Aplus2 không hoàn toàn độc lập với người viết codebook.", "",
            "Cách đọc: kappa gộp ở mức **vừa phải** (phần Aplus2 0,4–0,6 là vừa phải theo Landis–Koch; số gộp chỉ vừa qua ngưỡng 0,6). "
            "Loại bằng chứng: mẫu chọn trước bằng `sample.py` (seed 20261118); kappa đo **trước** khi bàn các ca lệch và không tính lại sau khi thống nhất.", "",
            "| Phần | Người mã hoá lại | Số ca | Trùng | Tỷ lệ trùng | pe | Cohen's kappa | KTC 95% |", "|---|---|---|---|---|---|---|---|"]
    for title, person, n, same, po, pe, kap, lo, hi in summary:
        head.append(f"| {title} | {person} | {n} | {same} | {po:.1%} | {pe:.3f} | "
                    + (f"{kap:.3f} | [{lo:.2f}; {hi:.2f}]" if kap == kap else "không tính được | ") + " |")
    if rs:
        lech = {k for k, b, _ in allitems if codes_before[k]["nhan"] != b}
        got = {(r["thi_nghiem"], r["feature"], r["test_id"]) for r in rs}
        if got != lech:
            sys.exit(f"DỪNG: agreement_thong_nhat.csv không khớp danh sách ca lệch (thiếu {sorted(lech - got)}, thừa {sorted(got - lech)}).")
        doi = [r for r in rs if r["nhan_chot"] != r["nhan_thuy_anh"]]
        for r in rs:
            k = (r["thi_nghiem"], r["feature"], r["test_id"])
            if r["nhan_chot"] != codes[k]["nhan"]:
                sys.exit(f"DỪNG: {k} chốt {r['nhan_chot']} nhưng ut_codes.csv vẫn ghi {codes[k]['nhan']}.")
        # Sau thống nhất (BG-16): Thuỳ Anh và Hiền bàn từng ca lệch. Ca Hiền đồng ý nhãn chốt thì coi như hai bên trùng;
        # ca chưa đồng ý vẫn tính là lệch.
        agreed = {(r["thi_nghiem"], r["feature"], r["test_id"]) for r in rs
                  if r.get("hien_dong_y", "").strip().lower() in ("co", "có")}
        after = [(codes[k]["nhan"], codes[k]["nhan"] if k in agreed else b) for k, b, _ in allitems]
        _, _, kap_after = kappa(after)
        con_lech = sum(a != b for a, b in after)
        body += ["## Thống nhất các ca lệch (BG-16)", "",
                 f"Từ `agreement_thong_nhat.csv`. Kappa ở bảng đầu là số đo **trước** thống nhất và là số dùng trong báo cáo.", "",
                 "| | Số ca lệch | Cohen's kappa (51 ca) |", "|---|---|---|",
                 f"| Trước thống nhất | {len(lech)} | {summary[-1][6]:.3f} |",
                 f"| Sau thống nhất | {con_lech} | {kap_after:.3f} |", "",
                 f"Thuỳ Anh đã đề xuất nhãn chốt cho {len(rs)}/{len(lech)} ca (đổi nhãn {len(doi)} ca); "
                 f"Hiền xét lại theo BG-16 (`bg16_gui_hien.md`, ý kiến ở `bg16_y_kien_hien.csv`) và đồng ý {len(agreed)}/{len(rs)} ca. "
                 "Ca chưa có đồng ý vẫn tính là lệch. "
                 "Với 8 ca Aplus2, người mã hoá lại là anh Hoàng; theo BAN_GIAO, Hiền là người thống nhất cùng Thuỳ Anh, "
                 "nên đây là thống nhất giữa hai người, không phải người mã hoá lại đổi nhãn. "
                 "Kappa sau thống nhất cao do cách tính (hai bên đã bàn với nhau), không phải độ tin cậy độc lập.", "",
                 "| thi_nghiem | feature | test_id | Thuỳ Anh | Mã hoá lại | Nhãn chốt | Lý do của Thuỳ Anh | Chốt bởi | Hiền đồng ý | Ý kiến của Hiền |",
                 "|---|---|---|---|---|---|---|---|---|---|"]
        body += [f"| {r['thi_nghiem']} | {r['feature']} | {r['test_id']} | {r['nhan_thuy_anh']} | {r['nhan_ma_hoa_lai']} | "
                 f"{r['nhan_chot']} | {r['ly_do'].replace('|', '/')} | {r['chot_boi']} | {r.get('hien_dong_y', '')} | {r.get('y_kien_hien', '').replace('|', '/')} |" for r in rs]
        body.append("")
    OUT.write_text("\n".join(head + [""] + body), encoding="utf-8")
    print(f"Đã ghi {OUT.relative_to(ROOT)}: " + "; ".join(f"{t} kappa {k:.3f} ({s}/{n})" for t, _, n, s, _, _, k, _, _ in summary))


if __name__ == "__main__":
    main()
