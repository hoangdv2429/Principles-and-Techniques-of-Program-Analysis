#!/usr/bin/env python3
"""BG-10: dựng gói gửi P1 từ ca đã chọn (goi/chon_ca.json) và kết quả BG-09.

Chạy từ gốc repo, sau `chon_ca.py bang` và `chon_ca.py chon`:
  python3 -B work/WS4-hao/pilot/dung_goi.py

Ghi vào work/WS4-hao/pilot/goi/:
  02_so_lieu.md  bảng số chép NGUYÊN dòng từ work/WS6-viet/xac_nhan/ket_qua.md (không tính lại)
  ca_<nhóm>.md   mỗi ca: kịch bản, đặc tả UT, báo cáo cổng 2, báo cáo cổng 4, test hai nhánh

Chỉ đọc file trong repo; không gọi model, không chạy benchmark.
"""
import difflib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GOI = Path(__file__).resolve().parent / "goi"
XN = ROOT / "work/WS6-viet/xac_nhan"
MACHINE = ROOT / "work/WS1-hoang/bg09-may-chinh/runs"
CAND = XN / "bg09/predictions/candidates"
# Quy tắc 9: không nêu tên công cụ BA tạo sinh trong gói.
CAM = [re.compile(p, re.I) for p in (r"master-?ba", r"/home/\w+")]


def die(msg):
    sys.exit("LỖI: " + msg)


def jl(p):
    return [json.loads(l) for l in p.read_text().splitlines() if l.strip()]


def mot(rows, i, nguon):
    r = [x for x in rows if x["instance_id"] == i]
    if len(r) != 1:
        die(f"{nguon}: {len(r)} dòng cho {i}")
    return r[0]


def lo_cua(i):
    for b in json.loads((XN / "schedule.json").read_text()):
        if i in b["instances"]:
            return b["batch"]
    die("không thấy lô của " + i)


def ma(files):
    return "\n\n".join(f"`{f['path']}`\n\n```python\n{f['content'].rstrip()}\n```" for f in files)


# Đoạn văn trong ket_qua.md được chép nguyên (cùng các bảng): hiệu và kiểm định, cảnh báo cổng 4, so sánh chi phí.
GIU = ("Hiệu KC_ngoài", "G4 trước sửa G4", "Gates có tổng token")


def so_lieu():
    """Chép nguyên các dòng bảng và câu kết luận từ ket_qua.md mục 2-4."""
    kq = (XN / "ket_qua.md").read_text().splitlines()
    out = ["# Số tổng hợp của lượt chạy", "",
           "Chép nguyên từ `work/WS6-viet/xac_nhan/ket_qua.md` (Việt, 14/12/2026; Duy đối chiếu độc lập, "
           "`work/WS7-duy/bg09/doi_chieu.md`). Gói không tính lại số nào.", "",
           "Loại bằng chứng: **theo giao thức** cho chỉ số chính KC_ngoài (hiệu, p, KTC); "
           "**mô tả** cho mọi số còn lại (giao thức BG-08 mục 6).", ""]
    muc = None
    for dong in kq:
        if dong.startswith("## "):
            muc = dong
            if any(dong.startswith(f"## {n}.") for n in (2, 3, 4)):
                out += ["", "#" + dong, ""]
            continue
        if muc is None or not any(muc.startswith(f"## {n}.") for n in (2, 3, 4)):
            continue
        if dong.startswith("|"):
            if not (out and out[-1].startswith("|")):
                out.append("")
            out.append(dong)
        elif dong.startswith(GIU):
            out += ["", dong]
    txt = "\n".join(out) + "\n"
    for c in CAM:
        if c.search(txt):
            die("02_so_lieu.md có chuỗi bị cấm: " + c.pattern)
    (GOI / "02_so_lieu.md").write_text(txt)


def ca(muc, cap):
    i = muc["ca_chon"]
    b = lo_cua(i)
    task = mot(jl(XN / f"bg09/inputs/{b}.Aplus.tasks.jsonl"), i, "tasks")
    gherkin = task["requirement"]["scenario"]["gherkin"].rstrip()
    ut = [f for f in task["environment"]["facts"] if "TC-UT-" in f]
    if len(ut) != 1:
        die("không tách được đặc tả UT của " + i)
    ut_dong = [d for d in ut[0].splitlines() if d.startswith("- TC-UT-")]

    control = mot(jl(CAND / f"{b}-final-control.jsonl"), i, "final-control")["files"]
    g_dau = mot(jl(CAND / f"{b}-initial.jsonl"), i, "initial")["files"]
    g_cuoi = mot(jl(CAND / f"{b}-final-gates.jsonl"), i, "final-gates")["files"]

    L = [f"# Ca {muc['nhom']}: {muc['cho_p1_thay']}", "",
         f"- **Ca:** `{i}` (repo mã nguồn mở {i.split('/')[0]}).",
         f"- **Nhóm:** {muc['nhom']}: {muc['dieu_kien']}. Nhóm có **{muc['so_ca']}** ca trên 38 cặp; "
         "ca này được chọn theo quy tắc ghi trước khi có kết quả (SHA256(`BG10|<instance_id>`) nhỏ nhất trong nhóm), "
         "không chọn tay.",
         f"- **Kết quả cuối (KC_ngoài: test diệt mọi mutant ngoài mẫu cổng 4):** "
         f"sinh một lần {'ĐẠT' if cap['kc_ngoai_control'] == '1' else 'KHÔNG đạt'}; "
         f"qua cổng {'ĐẠT' if cap['kc_ngoai_gates'] == '1' else 'KHÔNG đạt'}; "
         f"cảnh báo cổng 4 trên test cuối của nhánh qua cổng: {'CÒN' if cap['canh_bao_g4_gates'] == '1' else 'không'}.",
         "", "## 1. Kịch bản (Gherkin)", "", "```gherkin", gherkin, "```", "",
         "## 2. Đặc tả UT do công cụ BA tạo sinh viết (phần của kịch bản này)", "",
         "Công cụ viết từ file feature, không xem mã. Hai nhánh nhận cùng đặc tả.", ""] + ut_dong

    # Báo cáo cổng 2 và cổng 4 theo thứ tự lượt chạy trên máy chính.
    L += ["", "## 3. Báo cáo các cổng (nhánh qua cổng)", ""]
    thu_tu = ["initial-g2", "initial-g4", "after-g2-g2", "after-g2-g4", "after-g4-g2", "after-g4-g4"]
    ten = {"initial-g2": "Cổng 2, test lần đầu", "initial-g4": "Cổng 4, test lần đầu",
           "after-g2-g2": "Cổng 2, sau sửa theo cổng 2", "after-g2-g4": "Cổng 4, test sau cổng 2",
           "after-g4-g2": "Cổng 2, sau sửa theo cổng 4", "after-g4-g4": "Cổng 4, sau sửa theo cổng 4 (cùng 10 mutant)"}
    static = {}
    for p in sorted((XN / "bg09/receipts").glob(f"{b}*static*.jsonl")):
        for r in jl(p):
            if r["instance_id"] == i:
                static[p.name] = r["warnings"]
    L.append(f"- Kiểm tĩnh (heuristic): {'không cảnh báo' if not any(static.values()) else static}.")
    for st in thu_tu:
        runs = sorted(MACHINE.glob(f"BG09-{b}-gates-{st}-*"))
        for run in runs:
            if st.endswith("g2"):
                doc = json.loads((run / "receipt_g2.json").read_text())
                r = [x for x in doc["instances"] if x["instance_id"] == i]
                if not r:
                    continue
                r = r[0]
                buoc = "; ".join(map(str, r.get("failing_steps") or [])) or "không có bước trượt"
                L.append(f"- **{ten[st]}:** chạy kịch bản và mọi dòng Examples trên mã đúng: "
                         f"**{r['classification']}** ({buoc}).")
            else:
                doc = json.loads((run / "receipt_g4.json").read_text())
                r = [x for x in doc["instances"] if x["instance_id"] == i]
                if not r:
                    continue
                r = r[0]
                L.append(f"- **{ten[st]}:** chạy 10 mutant đã khoá: diệt **{r['killed']}**, sống **{r['survived']}** "
                         f"→ {'CẢNH BÁO' if r['warning'] else 'không cảnh báo'}.")
                sv = run / "survivors_g4.json"
                if r["warning"] and sv.exists():
                    s = [x for x in json.loads(sv.read_text())["instances"] if x["instance_id"] == i][0]
                    L += ["", "  Mutant sống (đây là phần báo cáo cổng 4 gửi cho phiên sửa):", ""]
                    for m in s["survivors"]:
                        L += [f"  - `{m['file']}` dòng {m['start'][0]}, phép {m['operator']}:", "",
                              "    ```diff"] + ["    " + d for d in m["diff"].rstrip().splitlines()] + ["    ```"]
                    L.append("")

    L += ["", "## 4. Test sinh ra", "",
          "### 4a. Nhánh sinh một lần (không qua cổng)", "", ma(control), "",
          "### 4b. Nhánh qua cổng: bản cuối (sau sửa)", "", ma(g_cuoi), ""]
    if g_dau != g_cuoi:
        a = "\n".join(f["content"] for f in g_dau).splitlines()
        c = "\n".join(f["content"] for f in g_cuoi).splitlines()
        L += ["### 4c. Nhánh qua cổng: thay đổi từ bản đầu sang bản cuối", "", "```diff"] + \
             list(difflib.unified_diff(a, c, "lần đầu", "bản cuối", lineterm="")) + ["```", ""]
    txt = "\n".join(L) + "\n"
    for c in CAM:
        if c.search(txt):
            die(f"ca {i}: có chuỗi bị cấm {c.pattern}")
    (GOI / f"ca_{muc['nhom']}.md").write_text(txt)
    return i


def main():
    chon = json.loads((GOI / "chon_ca.json").read_text())
    import csv
    cap = {r["instance_id"]: r for r in csv.DictReader((GOI / "cap.tsv").open(), delimiter="\t")}
    so_lieu()
    for muc in chon["nhom"]:
        if muc["ca_chon"]:
            print(muc["nhom"], ca(muc, cap[muc["ca_chon"]]))


if __name__ == "__main__":
    main()
