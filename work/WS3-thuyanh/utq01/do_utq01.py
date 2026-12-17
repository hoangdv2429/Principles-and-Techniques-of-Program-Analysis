"""Đo lại độc lập luật UTQ-01 trên 415 ca UT đã gán nhãn (đoạn UTQ-01 của chương 6).

Không gọi mã của công cụ BA tạo sinh. Luật được viết lại theo mô tả trong
`work/WS1-hoang/cong1-cong-cu/README.md`: ca UT còn hiệu lực (`status` = active)
mà `expected` và `steps` không có từ nội dung nào chung với bất kỳ bước `Then`
nào của feature (bỏ giá trị trong ngoặc kép và `<placeholder>`) thì bị báo.

Cách tách từ ở đây là của Thuỳ Anh, không chắc trùng từng chi tiết với công cụ,
nên script in cả bảng của mình và bảng ở `cong1_ket_qua.md` để đối chiếu.

Chạy từ gốc repo nhóm:  python3 work/WS3-thuyanh/utq01/do_utq01.py
Ghi: work/WS3-thuyanh/utq01/utq01_doi_chieu.md
Chỉ chạy trên 415 ca đã có nhãn; KHÔNG chạy trên đặc tả UT của BG-09
(để phần đo ngoài mẫu, nếu làm, gán nhãn mà chưa thấy kết quả luật).
"""
import csv, glob, json, re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent

STOP = set("""
a an the and or of to in on at by for with from into as is are be been being was were it its this that these
those then than there their them they he she we you i not no nor but if so do does did done has have had can
could should would will shall may might must also only same each any all both either neither such which who whom
whose what when where why how one two three new given step steps expected returned return returns result
value values equal equals exactly contains containing containing should using use used via per
""".split())


def words(text):
    return {w for w in re.findall(r"[a-z][a-z0-9_]*", text.lower()) if len(w) >= 3 and w not in STOP}


def then_steps(md):
    """Các bước Then (kể cả And/But nối sau Then) trong khối gherkin của intake."""
    m = re.search(r"```gherkin\n(.*?)```", md, re.S)
    out, in_then = [], False
    for ln in (m.group(1) if m else md).splitlines():
        s = ln.strip()
        kw = s.split(" ", 1)[0] if s else ""
        if kw == "Then":
            in_then = True
        elif kw in ("Given", "When") or s.startswith(("Scenario", "Examples", "Background", "Feature")):
            in_then = False
            continue
        elif kw not in ("And", "But", "*"):
            continue  # dòng bảng, tag, chú thích, mô tả
        if in_then:
            body = s.split(" ", 1)[1] if " " in s else ""
            body = re.sub(r'"[^"]*"', " ", body)
            body = re.sub(r"<[^>]*>", " ", body)
            out.append(words(body))
    return out


lab = {(r["thi_nghiem"], r["feature"], r["test_id"]): r["nhan"]
       for r in csv.DictReader(open(ROOT / "work/WS3-thuyanh/ut_codes.csv", encoding="utf-8-sig"))}
flag = {}
for exp in ("Aplus", "Aplus2"):
    for f in sorted(glob.glob(str(ROOT / f"results/{exp}/masterba/*/json/test_ut/DOC-TEST_UT-*.json"))):
        feat = f.split("/masterba/")[1].split("/")[0]
        targets = then_steps((ROOT / f"results/{exp}/intake/{feat}.md").read_text(encoding="utf-8"))
        for it in json.load(open(f, encoding="utf-8"))["content"]["items"]:
            if it.get("status", "active") != "active":
                continue
            w = words(it.get("expected", "") + " " + " ".join(it.get("steps", [])))
            flag[(exp, feat, it["test_id"])] = not any(w & t for t in targets)

missing = set(lab) - set(flag)
if missing:
    raise SystemExit(f"thiếu {len(missing)} ca có nhãn")

t = Counter((flag[k], lab[k] == "khong_kiem_duoc") for k in lab)
kk = t[(True, True)] + t[(False, True)]
bao = t[(True, True)] + t[(True, False)]
fp = Counter(k[1] for k in lab if flag[k] and lab[k] != "khong_kiem_duoc")
lech = Counter(k[1] for k in lab if lab[k] == "khong_kiem_duoc" and not flag[k])

# Mức instance (45 instance A+ mẫu vừa): instance nào có mọi ca UT được đưa đều bị luật báo,
# so với nhóm "mọi ca UT đều không kiểm được" (7 instance, Bảng 6.5).
inst_all_flag, inst_all_kkd = set(), set()
for line in open(ROOT / "results/Aplus2/Aplus.tasks.jsonl", encoding="utf-8"):
    r = json.loads(line)
    feat = r["instance_id"].split("/")[-1].split(".feature")[0]
    ids = re.findall(r"^- (TC-UT-\d{4}):", r["environment"]["facts"][-1], re.M)
    keys = [("Aplus2", feat, i) for i in ids]
    if all(flag[k] for k in keys):
        inst_all_flag.add(r["instance_id"])
    if all(lab[k] == "khong_kiem_duoc" for k in keys):
        inst_all_kkd.add(r["instance_id"])
n_inst = sum(1 for _ in open(ROOT / "results/Aplus2/Aplus.tasks.jsonl", encoding="utf-8"))

# Bảng của công cụ (Hoàng đo bằng mã công cụ), đọc từ file đã gộp, chỉ để đối chiếu.
goc = (ROOT / "work/WS1-hoang/cong1-cong-cu/cong1_ket_qua.md").read_text(encoding="utf-8")
g_bao = re.search(r"\| UTQ-01 báo \| (\d+) \| (\d+) \|", goc)
g_ko = re.search(r"\| Không báo \| (\d+) \| (\d+) \|", goc)
gfp = Counter({f: int(n) for f, n in re.findall(r"([\w-]+) (\d+)", goc.split("bị báo theo feature:")[1].split("\n")[0])})
G = {(True, True): int(g_bao[1]), (True, False): int(g_bao[2]), (False, True): int(g_ko[1]), (False, False): int(g_ko[2])}

L = ["# UTQ-01 trên 415 ca UT: đo lại độc lập và đối chiếu", "",
     "Sinh bởi `do_utq01.py` (Thuỳ Anh). Luật viết lại theo mô tả, không gọi mã công cụ. "
     "Luật được chọn sau khi xem nhãn, nên đây là đo trên chính dữ liệu chọn luật.", "",
     "| | Tự đo: `khong_kiem_duoc` | Tự đo: nhãn khác | Công cụ: `khong_kiem_duoc` | Công cụ: nhãn khác |",
     "|---|---|---|---|---|",
     f"| Báo | {t[(True, True)]} | {t[(True, False)]} | {G[(True, True)]} | {G[(True, False)]} |",
     f"| Không báo | {t[(False, True)]} | {t[(False, False)]} | {G[(False, True)]} | {G[(False, False)]} |", "",
     f"- Công cụ: báo {G[(True, True)] + G[(True, False)]} ca; bắt {G[(True, True)]}/{G[(True, True)] + G[(False, True)]} ca `khong_kiem_duoc` "
     f"({100 * G[(True, True)] / (G[(True, True)] + G[(False, True)]):.1f}%); {G[(True, False)]} ca nhãn khác, "
     f"{100 * G[(True, False)] / (G[(True, True)] + G[(True, False)]):.1f}% số ca bị báo; độ chính xác "
     f"{G[(True, True)]}/{G[(True, True)] + G[(True, False)]} ({100 * G[(True, True)] / (G[(True, True)] + G[(True, False)]):.1f}%).",
     f"- Tự đo: báo {t[(True, True)]}/{kk} ca `khong_kiem_duoc`; {bao} ca bị báo, trong đó {t[(True, False)]} ca nhãn khác.",
     "- Tự đo, ca `khong_kiem_duoc` bị báo (bắt được) theo feature: " + ", ".join(f"{f} {n}" for f, n in Counter(k[1] for k in lab if flag[k] and lab[k] == "khong_kiem_duoc").most_common()) + ".",
     "- Tự đo, ca nhãn khác bị báo theo feature: " + (", ".join(f"{f} {n}" for f, n in fp.most_common()) or "không có") + ".",
     "- Tự đo, ca `khong_kiem_duoc` không bị báo theo feature: " + (", ".join(f"{f} {n}" for f, n in lech.most_common()) or "không có") + ".",
     "- Khớp với công cụ: " + ("có, cả 4 ô." if t == Counter(G) else
                               "không; ca nhãn khác công cụ báo mà bản này không báo, theo feature: "
                               + (", ".join(f"{f} {n}" for f, n in (gfp - fp).items()) or "không có")
                               + "; bản này báo mà công cụ không báo: "
                               + (", ".join(f"{f} {n}" for f, n in (fp - gfp).items()) or "không có") + "."),
     f"- Mức instance ({n_inst} instance A+ mẫu vừa): {len(inst_all_flag)} instance có mọi ca UT được đưa đều bị báo; "
     f"{len(inst_all_kkd)} instance có mọi ca UT đều nhãn `khong_kiem_duoc`; trùng nhau {len(inst_all_flag & inst_all_kkd)}.",
     "  - Bị báo hết nhưng không phải toàn `khong_kiem_duoc`: " + (", ".join(f"`{i}`" for i in sorted(inst_all_flag - inst_all_kkd)) or "không có") + ".",
     "  - Toàn `khong_kiem_duoc` nhưng không bị báo hết: " + (", ".join(f"`{i}`" for i in sorted(inst_all_kkd - inst_all_flag)) or "không có") + ".",
     "  - Đây là theo bản tự đo; với bản của công cụ (báo thêm 22 ca ở `v2algodclient_responses`) số instance bị báo hết có thể khác.",
     ""]
(HERE / "utq01_doi_chieu.md").write_text("\n".join(L), encoding="utf-8")
print("\n".join(L))
