"""Kiểm mọi con số trong `rq4_ut_specs.md` (bản arXiv, RQ4 phần đặc tả UT) với nguồn tiếng Việt.

Tính lại từng số từ file nguồn trong `work/WS3-thuyanh/`, định dạng kiểu tiếng Anh,
rồi kiểm chuỗi đó có trong bản arXiv. Thiếu số nào thì báo và trả mã lỗi 1.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/arxiv/kiem_so.py
"""
import csv, json, re, sys
from collections import Counter
from pathlib import Path

W = Path(__file__).resolve().parents[1]          # work/WS3-thuyanh
text = (W / "arxiv/rq4_ut_specs.md").read_text(encoding="utf-8")
pct = lambda a, b: f"{100 * a / b:.1f}%"

d = json.load(open(W / "bao_ve/data.json", encoding="utf-8"))
codes = list(csv.DictReader(open(W / "ut_codes.csv", encoding="utf-8-sig")))
lab = d["labels"]
n = d["n_cases"]
can = []  # (mô tả, chuỗi cần có)

# Mã hoá 415 ca
can += [("tổng ca", f"{n} UT cases"),
        ("số feature", f"{len({r['feature'] for r in codes})} features"),
        ("pilot", f"{sum(r['thi_nghiem'] == 'Aplus' for r in codes)} in the pilot"),
        ("mẫu vừa", f"{sum(r['thi_nghiem'] == 'Aplus2' for r in codes)} in the medium sample")]
for k, ten in [("lap_examples", "Restates Examples"), ("khong_kiem_duoc", "Untestable"),
               ("ca_bien", "New boundary case"), ("mau_thuan", "Contradiction"), ("ca_loi", "New error case")]:
    can.append((k, f"| {ten} | {lab[k]} | {pct(lab[k], n)} |"))
can += [("lệch đối tượng", f"Of the {lab['khong_kiem_duoc']} untestable cases, {d['lech_doi_tuong']} check the wrong object"),
        ("ca biên", f"Only {lab['ca_bien']} cases, in {['zero','one','two','three','four'][len({r['feature'] for r in codes if r['nhan'] == 'ca_bien'})]} features")]
readme = (W / "README.md").read_text(encoding="utf-8")
if "24 ca từng ca, 391 ca theo nhóm" in readme:
    can += [("duyệt", "reviewed 24 cases one by one and the remaining 391 in groups")]
else:
    can += [("README ghi cách duyệt 24/391", "<không thấy trong README>")]

# Đồng thuận
ag = (W / "agreement.md").read_text(encoding="utf-8")
m = re.search(r"\| Gộp \| cả hai \| (\d+) \| (\d+) \| [^|]+\| [^|]+\| ([\d.]+) \| \[([\d.]+); ([\d.]+)\] \|", ag)
can += [("trùng", f"{m[2]}/{m[1]} cases"),
        ("kappa", f"κ = {float(m[3]):.2f} (95% bootstrap CI [{m[4]}, {m[5]}])")]
nham = ag.split("## Gộp pilot và A+ mẫu vừa")[1]
r_lap = re.search(r"\| lap_examples \| (\d+) \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", nham)
lech = int(m[1]) - int(m[2])
can += [("ca lệch lap/kkd", f"{['Zero','One','Two','Three','Four','Five','Six','Seven','Eight','Nine'][int(r_lap[5])]} of the {['zero','one','two','three','four','five','six','seven','eight','nine'][lech]} disagreements")]

# A+ so với A
N = d["n_inst"]
for k, ten in [("pass", "Pass@1"), ("kc", "KC@1")]:
    v = d[k]
    can.append((ten, f"| {ten} | {pct(v['A1'], N)} | {pct(v['A2'], N)} | {pct(v['P1'], N)} | {pct(v['P2'], N)} |"))
kc = d["kc"]
diff = [kc[p] - kc[a] for p in ("P1", "P2") for a in ("A1", "A2")]
can += [("KC trung bình", f"both reach KC on {int(d['kc_avg_A'])}/{N} instances ({pct(d['kc_avg_A'], N)})"),
        ("KC trung bình bằng nhau", "KC 46.7% for both" if d["kc_avg_A"] == d["kc_avg_P"] == 21 else "<KC trung bình khác>"),
        ("chênh", f"(−{-min(diff)} to +{max(diff)} instances)"),
        ("dao động A", f"rerunning A changes the KC outcome of {d['flip_A']} instances"),
        ("dao động A+", f"rerunning A+ changes {d['flip_P']}"),
        ("hạn mức", f"{d['quota_inst']}/{N} instances of A+ run 2")]

# UTQ-01
u = (W / "utq01/utq01_doi_chieu.md").read_text(encoding="utf-8")
b = re.search(r"\| Báo \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", u)
k = re.search(r"\| Không báo \| (\d+) \| (\d+) \| (\d+) \| (\d+) \|", u)
tu_kkd, tu_fp, cc_kkd, cc_fp = map(int, b.groups())
cc_kkd_all = cc_kkd + int(k[3])
cc_flag = cc_kkd + cc_fp
gfp = re.search(r"theo feature: ([\w-]+) (\d+); bản này báo", u)
can += [("báo", f"it flags {cc_flag} cases"),
        ("bắt", f"catches {cc_kkd}/{cc_kkd_all} untestable cases ({pct(cc_kkd, cc_kkd_all)})"),
        ("độ chính xác", f"precision is {cc_kkd}/{cc_flag} ({pct(cc_kkd, cc_flag)})"),
        ("báo nhầm", f"The {cc_fp} false alarms come from four features"),
        ("tự đo", f"also catches {tu_kkd}/{cc_kkd_all} but raises {tu_fp} false alarms"),
        ("chênh 22", f"all {gfp[2]} extra flags of the tool are in one feature (`{gfp[1]}`)")]

bat = dict((f, int(n)) for f, n in re.findall(r"([\w-]+) (\d+)", u.split("bị báo (bắt được) theo feature:")[1].split("\n")[0]))
paths = {f: n for f, n in bat.items() if f.endswith("_paths")}
can += [("102 từ *_paths", f"All {sum(bat.values())} catches come from the two `*_paths` features"
         if len(paths) == 2 and sum(paths.values()) == sum(bat.values()) == cc_kkd else "<bắt không chỉ ở *_paths, sửa câu>"),
        ("bỏ sót", f"the rule misses the other {['zero','one','two','three','four','five','six'][cc_kkd_all - cc_kkd]} untestable cases")]

# 7 instance mọi ca không kiểm được (Bảng 6.5, KC A và A+)
r7 = re.search(r"\| Mọi ca đều không kiểm được \| (\d+) \| (\d+)% \| (\d+)% \|", (W / "ut_vs_aplus.md").read_text(encoding="utf-8"))
can += [("7 instance", f"on the {r7[1]} instances whose UT cases are all untestable, KC is {r7[2]}% for A and {r7[3]}% for A+")]

# UTQ-01 ngoài mẫu (50 ca, bước 3)
km = (W / "utq01/ngoai_mau/ket_qua.md").read_text(encoding="utf-8")
pb = dict((k, int(v)) for k, v in re.findall(r"`(\w+)` (\d+)", km.split("Phân bố nhãn:")[1].split("\n")[0]))
chinh = km.split("**Kết quả chính")[1].split("**Phân tích phụ")[0]
kb = re.search(r"\| Luật báo \| (\d+) \| (\d+) \|", chinh)
kk = re.search(r"\| Luật không báo \| (\d+) \| (\d+) \|", chinh)
n50 = sum(map(int, kb.groups())) + sum(map(int, kk.groups()))
so = ["no", "one", "two", "three", "four", "five", "six"]
can += [("mẫu ngoài", f"We drew {n50} UT cases"),
        ("phân bố ngoài mẫu", f"{pb.get('lap_examples', 0)} cases restating Examples, {pb.get('ca_bien', 0)} new boundary cases and "
                              f"{so[pb.get('khong_kiem_duoc', 0)]} untestable case"),
        ("báo ngoài mẫu", f"The rule flagged {int(kb[1]) + int(kb[2])}/{n50} cases, and that flag was a false alarm"
                          if (int(kb[1]), int(kb[2])) == (0, 1) else "<kết quả ngoài mẫu đổi, sửa câu>")]

# UTQ-01 trên 109 ca sinh lại của hai feature *_paths (bước 3)
k9 = (W / "utq01/paths_109/ket_qua.md").read_text(encoding="utf-8")
gop = k9.split("**Gộp hai feature**")[1].split("**v2algod")[0]
gb = re.search(r"\| Luật báo \| (\d+) \| (\d+) \|", gop)
gk = re.search(r"\| Luật không báo \| (\d+) \| (\d+) \|", gop)
n109 = sum(map(int, gb.groups())) + sum(map(int, gk.groups()))
kkd109 = int(gb[1]) + int(gk[1])
can += [("109 ca", f"re-measured on the {n109} active cases"),
        ("109 đều kkd", f"All {kkd109} are untestable" if kkd109 == n109 else "<không phải cả 109 ca kkd, sửa câu>"),
        ("bắt 109", f"the rule catches {gb[1]}/{kkd109} with no false alarm" if gb[2] == "0" else "<có báo nhầm, sửa câu>"),
        ("sót vì request", "missing one case whose steps mention a \"request\"" if int(gk[1]) == 1 and "`request`" in k9 else "<ca sót đổi, sửa câu>"),
        ("trả lời 109", f"still catches {gb[1]}/{kkd109} on regenerated specifications")]

thieu = [(t, s) for t, s in can if s not in text]
for t, s in can:
    print(("OK   " if (t, s) not in thieu else "THIẾU"), t, "|", s)
print(f"{len(can) - len(thieu)}/{len(can)} số khớp")
sys.exit(1 if thieu else 0)
