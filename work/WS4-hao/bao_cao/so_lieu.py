"""Tính mọi con số dùng trong ch6_devbench.md (BG-11, phần DevBench) từ dữ liệu gốc.

Chạy từ gốc repo:  python work/WS4-hao/bao_cao/so_lieu.py
Ghi ra:            work/WS4-hao/bao_cao/so_lieu.md

Chỉ đọc, không gọi model, không chạy Gradle:
- work/WS4-hao/prd_review.md (bảng tổng hợp: C3(ii), điểm độ rõ)
- work/WS4-hao/rq1_devbench.csv, work/WS4-hao/do_phu.csv (bản đối chiếu của Hào)
- work/WS5-luu/junit_hao/do_phu.csv, so_sanh_ca_ut.csv (số chính thức của Lưu)
- results/DevBench/: đặc tả UT (JSON), logs/<repo>.<giai đoạn>.log, timings.tsv

Script dừng (assert) nếu bản của Hào và số chính thức của Lưu lệch nhau.
"""
import csv
import glob
import json
import os
import re
import sys
from collections import Counter

sys.stdout.reconfigure(encoding="utf-8")

GOC = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
WS4 = os.path.join(GOC, "work", "WS4-hao")
LUU = os.path.join(GOC, "work", "WS5-luu", "junit_hao")
DB = os.path.join(GOC, "results", "DevBench")
REPOS = ["idcenter", "java_heap"]


def doc_csv(p):
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def pct(a, b):
    return f"{100 * a / b:.1f}".replace(".", ",") + "%"


def so(x):
    return str(x).replace(".", ",")


# 1. Bảng tổng hợp PRD (5 repo)
prd = {}
with open(os.path.join(WS4, "prd_review.md"), encoding="utf-8") as f:
    trong_bang = False
    for dong in f:
        if dong.startswith("## Bảng tổng hợp"):
            trong_bang = True
            continue
        if trong_bang and dong.startswith("## "):
            break
        if trong_bang and dong.startswith("| ") and not dong.startswith("| Repo"):
            o = [c.strip() for c in dong.strip().strip("|").split("|")]
            if len(o) < 9:
                continue
            m = re.search(r"(\d+)/(\d+) \((\d+)%\)", o[4])
            prd[o[0]] = {"c3ii": f"{m.group(1)}/{m.group(2)} ({m.group(3)}%)",
                         "diem": o[7].strip("*")}
assert len(prd) == 5, prd

# 2. Đặc tả UT do công cụ BA tạo sinh
dac_ta = {}
for r in REPOS:
    p = glob.glob(os.path.join(DB, "*", r, "json", "test_ut", "DOC-TEST_UT-0001.v1.json"))
    assert len(p) == 1, p
    c = json.load(open(p[0], encoding="utf-8"))["content"]
    dac_ta[r] = {"ca": len(c["items"]), "loai_tru": len(c["exclusions"])}

# 3. Lượt chạy công cụ BA: câu hỏi mở ở bước SRS, token, thời gian
luot = {}
cau_hoi_srs = {}  # repo -> [(tập REQ được nhắc, nguyên văn câu hỏi)] ở bước SRS
for r in REPOS:
    tok, cau_hoi = 0, 0
    for p in glob.glob(os.path.join(DB, "logs", f"{r}.*.log")):
        d = json.load(open(p, encoding="utf-8"))
        tok += d["tokens_used"]
        if d["stage"] == "SRS":
            cau_hoi = len(d["open_questions"])
            srs_trao_doi = (d["exchanges"], d["reasked"], len(d["escalations"]))
            cau_hoi_srs[r] = [(set(re.findall(r"REQ-\d{4}", q.split(":")[0])), q)
                              for q in d["open_questions"]]
    giay = 0
    with open(os.path.join(DB, "timings.tsv"), encoding="utf-8") as f:
        for dong in f:
            o = dong.rstrip("\n").split("\t")
            if o[1] == r:
                assert o[4] == "rc=0", o
                giay += int(o[3].rstrip("s"))
    luot[r] = {"token": tok, "cau_hoi_srs": cau_hoi, "giay": giay, "srs_trao_doi": srs_trao_doi}

# 3b. Truy vết mỗi ca UT lên REQ (verifies -> refines -> realizes -> derives_from),
#     để biết ca nào kiểm một yêu cầu đang có câu hỏi mở chưa được trả lời.
TRUY = ("verifies", "refines", "realizes", "derives_from")
ca_req = {}  # (repo, test_id) -> tập REQ
for r in REPOS:
    muc = {}
    for p in glob.glob(os.path.join(DB, "*", r, "json", "*", "*.json")):
        for it in json.load(open(p, encoding="utf-8"))["content"].get("items", []):
            muc[it.get("item_id") or it.get("test_id")] = it

    def len_req(i, da_xem):
        if i in da_xem:
            return set()
        da_xem.add(i)
        if re.fullmatch(r"REQ-\d{4}", i):
            return {i}
        it = muc.get(i, {})
        ra = set()
        for k in TRUY:
            for x in it.get(k, []):
                ra |= len_req(x, da_xem)
        return ra

    for it in json.load(open(glob.glob(os.path.join(DB, "*", r, "json", "test_ut", "*.json"))[0],
                             encoding="utf-8"))["content"]["items"]:
        ca_req[(r, it["test_id"])] = len_req(it["item_id"], set())
    assert all(ca_req[(r, t)] for (rr, t) in ca_req if rr == r), f"{r}: có ca UT không truy được lên REQ"

# 4. Kết quả từng ca (bản đối chiếu của Hào)
rq1 = doc_csv(os.path.join(WS4, "rq1_devbench.csv"))
kq = {}
for r in REPOS + ["tong"]:
    h = [x for x in rq1 if r == "tong" or x["repo"] == r]
    dat = [x for x in h if x["dat"] == "co"]
    kq[r] = {
        "ca": len(h),
        "bien_dich": sum(x["bien_dich"] == "co" for x in h),
        "chay": sum(x["chay"] == "co" for x in h),
        "dat": len(dat),
        "truot": sum(x["chay"] == "co" and x["dat"] != "co" for x in h),
        "khong_anh_xa": sum(x["muc_anh_xa"] == "khong_anh_xa" for x in h),
        "dat_theo_muc": Counter(x["muc_anh_xa"] for x in dat),
        "muc": Counter(x["muc_anh_xa"] for x in h),
        "dung_prd": Counter(x["dac_ta_dung_prd"] for x in h),
        "truot_id": [x["test_id"] for x in h if x["chay"] == "co" and x["dat"] != "co"],
        "muc_x_prd": Counter((x["muc_anh_xa"], x["dac_ta_dung_prd"]) for x in h),
    }

# Ca trượt và ca có dac_ta_dung_prd khác "co": câu hỏi mở ở bước SRS nhắc tới REQ mà ca đó truy về.
chu_y = []
for x in rq1:
    if (x["chay"] == "co" and x["dat"] != "co") or x["dac_ta_dung_prd"] != "co":
        reqs = ca_req[(x["repo"], x["test_id"])]
        hoi = [i + 1 for i, (rq, _) in enumerate(cau_hoi_srs[x["repo"]]) if rq & reqs]
        chu_y.append((x, sorted(reqs), hoi))

# 5. Độ phủ: bản của Hào so với số chính thức của Lưu
phu_hao = {(x["repo"], x["lan"]): x for x in doc_csv(os.path.join(WS4, "do_phu.csv"))}
phu_luu = {(x["repo"], x["luot"]): x for x in doc_csv(os.path.join(LUU, "do_phu.csv"))}
for k, h in phu_hao.items():
    l = phu_luu[k]
    assert (h["line_phu"], h["line_tong"], h["branch_phu"], h["branch_tong"]) == \
           (l["line_covered"], l["line_total"], l["branch_covered"], l["branch_total"]), k
ss = doc_csv(os.path.join(LUU, "so_sanh_ca_ut.csv"))
khop = sum(x["khop"] == "co" for x in ss)
assert khop == len(ss) == kq["tong"]["ca"], (khop, len(ss))
jh_sau = phu_luu[("java_heap", "sau")]

# 5b. Thang kết quả (sinh → biên dịch → nối → thực thi → oracle): mỗi ca dừng ở khâu nào.
#     Biên dịch thực tế lấy từ số đo của Lưu: lượt "sau" build được và có thêm đúng số ca UT của repo.
thang = {}
for r in REPOS:
    t, s = phu_luu[(r, "truoc")], phu_luu[(r, "sau")]
    assert t["build_ok"] == s["build_ok"] == "1", r
    moi = int(s["so_test"]) - int(t["so_test"])
    assert moi == kq[r]["ca"], (r, moi)
    assert int(s["bo_qua"]) == kq[r]["khong_anh_xa"], r
    v = kq[r]
    assert v["dat"] + v["truot"] + v["khong_anh_xa"] == v["ca"], r
    thang[r] = {"sinh": v["ca"], "bien_dich": moi, "noi": v["ca"] - v["khong_anh_xa"],
                "thuc_thi": v["chay"], "dat": v["dat"]}
thang["tong"] = {k: sum(thang[r][k] for r in REPOS) for k in thang[REPOS[0]]}

# 6. Ghi so_lieu.md
L = []
w = L.append
w("# Số liệu cho chương 6, phần DevBench")
w("")
w("Sinh bởi `so_lieu.py`; không sửa tay. Chạy lại: `python work/WS4-hao/bao_cao/so_lieu.py` từ gốc repo.")
w("")
w("## Chọn repo (từ `prd_review.md`)")
w("")
w("| Repo | C3(ii) có oracle | Điểm độ rõ |")
w("|---|---|---|")
for k, v in prd.items():
    w(f"| {k} | {v['c3ii']} | {v['diem']} |")
w("")
w("## Lượt chạy công cụ BA tạo sinh (`results/DevBench/`)")
w("")
w("| Repo | Ca UT | Mục thiết kế bị loại khỏi đặc tả UT | Câu hỏi mở ở bước SRS | SRS: exchanges / reasked / escalations | Token | Thời gian 4 giai đoạn |")
w("|---|---|---|---|---|---|---|")
for r in REPOS:
    token = f"{luot[r]['token']:,}".replace(",", ".")
    w(f"| {r} | {dac_ta[r]['ca']} | {dac_ta[r]['loai_tru']} | {luot[r]['cau_hoi_srs']} | "
      f"{' / '.join(map(str, luot[r]['srs_trao_doi']))} | {token} | {luot[r]['giay']} giây ({so(round(luot[r]['giay'] / 60, 1))} phút) |")
w("")
w("## Kết quả từng ca (`rq1_devbench.csv`)")
w("")
w("| Phạm vi | Ca UT | Biên dịch* | Chạy | Đạt | Trượt | Không ánh xạ | Chạy/ca | Đạt/ca | Đạt/chạy |")
w("|---|---|---|---|---|---|---|---|---|---|")
for r in REPOS + ["tong"]:
    v = kq[r]
    w(f"| {r} | {v['ca']} | {v['bien_dich']} | {v['chay']} | {v['dat']} | {v['truot']} | {v['khong_anh_xa']} | "
      f"{pct(v['chay'], v['ca'])} | {pct(v['dat'], v['ca'])} | {pct(v['dat'], v['chay'])} |")
w("")
w("\\* Quy ước: ca `khong_anh_xa` có phương thức `@Disabled`, tính là không biên dịch, không chạy, không đạt.")
w("")
w("| Phạm vi | Ca trượt | Đạt theo mức ánh xạ (du / dien_giai / mot_phan) | Mọi ca theo mức (du / dien_giai / mot_phan / khong_anh_xa) | dac_ta_dung_prd (co / khong_ro / khong) |")
w("|---|---|---|---|---|")
for r in REPOS + ["tong"]:
    v = kq[r]
    d, m, p = v["dat_theo_muc"], v["muc"], v["dung_prd"]
    w(f"| {r} | {', '.join(v['truot_id']) or '-'} | {d['du']} / {d['dien_giai']} / {d['mot_phan']} | "
      f"{m['du']} / {m['dien_giai']} / {m['mot_phan']} / {m['khong_anh_xa']} | {p['co']} / {p['khong_ro']} / {p['khong']} |")
w("")
w("## Thang kết quả: số ca còn lại sau mỗi khâu")
w("")
w("Biên dịch là số thực tế: lượt \"sau\" của Lưu build được và có thêm đúng số ca UT của repo (kể cả phương thức `@Disabled`). "
  "Ca `khong_anh_xa` dừng ở khâu nối. Cột \"biên dịch\" trong `rq1_devbench.csv` theo quy ước TASK.md nên khác số này.")
w("")
w("| Phạm vi | Sinh | Biên dịch | Nối | Thực thi | Đạt oracle | Không đạt | Dừng ở nối / không đạt |")
w("|---|---|---|---|---|---|---|---|")
for r in REPOS + ["tong"]:
    v = thang[r]
    kd = v["sinh"] - v["dat"]
    w(f"| {r} | {v['sinh']} | {v['bien_dich']} | {v['noi']} | {v['thuc_thi']} | {v['dat']} | {kd} | "
      f"{v['bien_dich'] - v['noi']}/{kd} |")
w("")
w("Mức ánh xạ × `dac_ta_dung_prd` (cả 52 ca):")
w("")
w("| Mức ánh xạ | co | khong_ro | khong |")
w("|---|---|---|---|")
for m in ["du", "dien_giai", "mot_phan", "khong_anh_xa"]:
    c = kq["tong"]["muc_x_prd"]
    w(f"| {m} | {c[(m, 'co')]} | {c[(m, 'khong_ro')]} | {c[(m, 'khong')]} |")
w("")
w("## Câu hỏi mở ở bước SRS (nguyên văn, đánh số theo thứ tự trong log)")
w("")
for r in REPOS:
    w(f"**{r}**")
    w("")
    for i, (_, q) in enumerate(cau_hoi_srs[r], 1):
        w(f"{i}. {q}")
    w("")
w("## Ca trượt hoặc `dac_ta_dung_prd` khác `co`: REQ truy về và câu hỏi mở nhắc tới REQ đó")
w("")
w("Truy vết: `verifies` → `refines` → `realizes` → `derives_from`. Một ca thường truy về nhiều REQ, nên cột câu hỏi chỉ cho biết có câu hỏi chạm cùng yêu cầu, không chứng minh câu hỏi nói đúng chỗ ca kiểm; đọc nguyên văn ở trên.")
w("")
w("Nếu đánh dấu \"cần xác nhận\" mọi ca UT truy về ít nhất một REQ có câu hỏi mở ở bước SRS:")
w("")
w("| Repo | Ca bị đánh dấu / tổng | Trong đó ca trượt |")
w("|---|---|---|")
for r in REPOS:
    h = [x for x in rq1 if x["repo"] == r]
    req_hoi = set().union(*[rq for rq, _ in cau_hoi_srs[r]])
    dd = [x for x in h if ca_req[(r, x["test_id"])] & req_hoi]
    tr = [x for x in dd if x["chay"] == "co" and x["dat"] != "co"]
    w(f"| {r} | {len(dd)}/{len(h)} | {len(tr)}/{kq[r]['truot']} |")
w("")
w("| Repo | Ca | Kết quả | Mức ánh xạ | dac_ta_dung_prd | REQ | Câu hỏi mở số |")
w("|---|---|---|---|---|---|---|")
for x, reqs, hoi in chu_y:
    ketqua = "đạt" if x["dat"] == "co" else ("trượt" if x["chay"] == "co" else "không chạy")
    w(f"| {x['repo']} | {x['test_id']} | {ketqua} | {x['muc_anh_xa']} | {x['dac_ta_dung_prd']} | "
      f"{', '.join(reqs)} | {', '.join(map(str, hoi)) or '-'} |")
w("")
w("## Độ phủ JaCoCo (khớp `work/WS5-luu/junit_hao/do_phu.csv`)")
w("")
w("| Repo | Dòng trước → sau | Tăng (điểm) | Nhánh trước → sau | Tăng (điểm) |")
w("|---|---|---|---|---|")
for r in REPOS:
    t, s = phu_hao[(r, "truoc")], phu_hao[(r, "sau")]
    dl = so(round(float(s["line_cov"]) - float(t["line_cov"]), 1))
    db = so(round(float(s["branch_cov"]) - float(t["branch_cov"]), 1))
    w(f"| {r} | {so(t['line_cov'])}% → {so(s['line_cov'])}% ({t['line_phu']} → {s['line_phu']} / {s['line_tong']}) | +{dl} | "
      f"{so(t['branch_cov'])}% → {so(s['branch_cov'])}% ({t['branch_phu']} → {s['branch_phu']} / {s['branch_tong']}) | +{db} |")
w("")
w("## Đối chiếu với số chính thức của Lưu")
w("")
w(f"- Từng ca: khớp {khop}/{len(ss)}.")
w("- Độ phủ dòng và nhánh: khớp cả 4 lượt (số dòng, nhánh được phủ và tổng).")
w(f"- java_heap lượt \"sau\" theo JUnit: tổng {jh_sau['so_test']} test, đạt {jh_sau['dat']}, bỏ qua {jh_sau['bo_qua']} "
  f"(cách ghi theo `DECISIONS.md` 01/12/2026).")
w("")

ra = os.path.join(WS4, "bao_cao", "so_lieu.md")
with open(ra, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(L))
print("\n".join(L))
