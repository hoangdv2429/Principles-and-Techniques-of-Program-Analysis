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


# Đoạn văn trong ket_qua.md mục 2-4 được chép nguyên (cùng các bảng): hiệu và kiểm định; cảnh báo cổng 4;
# vì sao FPR cuối bằng 0 và các mục NA; so sánh chi phí; chi phí BA dùng chung (review Việt #85, điểm 3).
GIU = ("Hiệu KC_ngoài", "G4 trước sửa G4", "FPR benchmark trước sửa ở gates", "Gates có tổng token", "BA dùng chung")


def muc5(kq):
    """Mục 5 của ket_qua.md, chép nguyên: cải thiện, giới hạn và chi phí, câu kết (yêu cầu của Hoàng, #83).
    Trả về các dòng, bỏ tiêu đề mục; hạ tiêu đề con một bậc."""
    try:
        a = next(k for k, d in enumerate(kq) if d.startswith("## 5."))
    except StopIteration:
        die("ket_qua.md không có mục 5")
    b = next((k for k in range(a + 1, len(kq)) if kq[k].startswith("## ")), len(kq))
    dong = [("#" + d if d.startswith("### ") else d) for d in kq[a + 1:b]]
    while dong and not dong[0].strip():
        dong.pop(0)
    return dong


def so_lieu():
    """Chép nguyên các dòng bảng và câu kết luận từ ket_qua.md mục 2-4."""
    kq = (XN / "ket_qua.md").read_text().splitlines()
    out = ["# Số tổng hợp của lượt chạy", "",
           "Chép nguyên từ `work/WS6-viet/xac_nhan/ket_qua.md` (Việt, 14/12/2026; Duy đối chiếu độc lập, "
           "`work/WS7-duy/bg09/doi_chieu.md`). Gói không tính lại số nào.", "",
           "Loại bằng chứng: **theo giao thức** cho chỉ số chính KC_ngoài (hiệu, p, KTC); "
           "**mô tả** cho mọi số còn lại (giao thức BG-08 mục 6).", ""]
    m5 = muc5(kq)
    if any(d.startswith("#### Cải thiện quan sát được") for d in m5):
        out += ["## Cải thiện, giới hạn và chi phí (ket_qua.md mục 5)", ""]
    else:
        print("CHÚ Ý: mục 5 của ket_qua.md chưa có đoạn 'Cải thiện quan sát được' (#88 chưa gộp); "
              "chép mục 5 hiện có, chạy lại khi #88 gộp", file=sys.stderr)
        out += ["## Giới hạn và diễn giải (ket_qua.md mục 5)", ""]
    out += m5 + ["", "## Bảng chi tiết (ket_qua.md mục 2–4)"]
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


# Lưu ý đặt đầu mỗi ca (review Việt #85, điểm 1 và 5). Chỉ diễn giải, không có số mới.
LUU_Y_CHUNG = [
    "- KC_ngoài tính trên các mutant **ngoài mẫu feedback**: phiên sửa không nhận diff hay kết quả của các mutant này. "
    "Không có nghĩa là model chưa từng thấy đoạn mã đó.",
    "- \"Cảnh báo\" của cổng 4 là theo benchmark: còn mutant sống trong 10 mutant đã khoá. Chưa xác định mutant sống "
    "có làm sai hợp đồng của kịch bản hay không (chưa có nhãn hợp đồng được duyệt).",
    "- Hiệu đo được là của cả quy trình (cổng, một lượt sửa, thông tin mutant), không tách riêng từng cổng.",
]
LUU_Y = {
    "N1": ["- Ở ca này, bản sửa đổi cách dựng dữ liệu thử (mở file DOCX và lấy font của style, thay cho dựng phần tử XML "
           "trực tiếp), và nhiều mutant sống lúc đầu nằm trên đường đọc package và style. KC_ngoài tăng có thể đến từ "
           "đường thực thi rộng hơn; điều đó không tự chứng minh assertion kiểm nghiệp vụ chặt hơn."],
    "N3": ["- \"Báo đúng\" ở nhóm này nghĩa là đúng theo benchmark (mutant vẫn sống), không phải đã chứng minh test "
           "bỏ sót một vi phạm hợp đồng."],
}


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
         "", "**Lưu ý khi đọc**", ""] + LUU_Y_CHUNG + LUU_Y.get(muc["nhom"], []) + [
         "", "## 1. Kịch bản (Gherkin)", "", "```gherkin", gherkin, "```", "",
         "## 2. Đặc tả UT do công cụ BA tạo sinh viết (phần của kịch bản này)", "",
         "Công cụ viết từ file feature, không xem mã. Hai nhánh nhận cùng đặc tả.", ""] + ut_dong

    # Báo cáo cổng 2 và cổng 4 theo thứ tự lượt chạy trên máy chính.
    L += ["", "## 3. Báo cáo các cổng (nhánh qua cổng)", ""]
    thu_tu = ["initial-g2", "initial-g4", "after-g2-g2", "after-g2-g4", "after-g4-g2", "after-g4-g4"]
    ten = {"initial-g2": "Cổng 2, test lần đầu", "initial-g4": "Cổng 4, test lần đầu",
           "after-g2-g2": "Cổng 2, sau sửa theo cổng 2", "after-g2-g4": "Cổng 4, sau bước cổng 2",
           "after-g4-g2": "Cổng 2, sau sửa theo cổng 4", "after-g4-g4": "Cổng 4, sau sửa theo cổng 4 (cùng 10 mutant)"}
    static = {}
    for p in sorted((XN / "bg09/receipts").glob(f"{b}*static*.jsonl")):
        for r in jl(p):
            if r["instance_id"] == i:
                static[p.name] = r["warnings"]
    L.append(f"- Kiểm tĩnh (heuristic): {'không cảnh báo' if not any(static.values()) else static}.")
    sua_g2 = any(x["instance_id"] == i
                 for run in MACHINE.glob(f"BG09-{b}-gates-after-g2-g2-*")
                 for x in json.loads((run / "receipt_g2.json").read_text())["instances"])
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
                nhan = ten[st]
                if st == "after-g2-g4" and not sua_g2:
                    nhan = "Cổng 4, test lần đầu (đã qua cổng 2, không phải sửa)"
                L.append(f"- **{nhan}:** chạy 10 mutant đã khoá: diệt **{r['killed']}**, sống **{r['survived']}** "
                         f"→ {'CẢNH BÁO' if r['warning'] else 'không cảnh báo'}.")
                sv = run / "survivors_g4.json"
                if r["warning"] and sv.exists():
                    s = [x for x in json.loads(sv.read_text())["instances"] if x["instance_id"] == i][0]
                    if st == "after-g4-g4":
                        L += ["", "  Mutant còn sống sau lần sửa (kết quả kiểm lại; theo giao thức không có thêm phiên sửa):", ""]
                    else:
                        L += ["", "  Mutant sống (báo cáo cổng 4 gửi cho phiên sửa, một lần):", ""]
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
