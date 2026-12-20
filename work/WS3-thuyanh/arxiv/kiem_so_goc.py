"""Kiểm mọi con số trong `original_study.md` (bản arXiv, mục quan hệ với bài Req2Test-Bench gốc).

Đọc số từ `doi_chieu_bai_goc.md` (sinh bởi `doi_chieu_bai_goc.py`) và `kiem_hinh3.md`
(sinh bởi `kiem_hinh3.py`), tính lại thứ hạng, trung bình và chênh, rồi kiểm từng chuỗi
có trong bản arXiv. Thiếu số nào thì báo và trả mã lỗi 1.

Chạy từ gốc repo:  python3 work/WS3-thuyanh/arxiv/kiem_so_goc.py
"""
import re, sys
from pathlib import Path

W = Path(__file__).resolve().parents[1]          # work/WS3-thuyanh
text = (W / "arxiv/original_study.md").read_text(encoding="utf-8")
dc = (W / "doi_chieu_bai_goc.md").read_text(encoding="utf-8")
h3 = (W / "kiem_hinh3.md").read_text(encoding="utf-8")
so = lambda s: float(s.replace(",", "."))
can = []

# Bảng 8 dự án của bài gốc (đọc từ Hình 3)
bang = re.findall(r"^\| ([^|]+?) \| (\d+) \| ([\d.]+)% \| ([\d.]+)% \|$", dc, re.M)
assert len(bang) == 8, f"đọc được {len(bang)} dòng, cần 8"
du_an = {ten: (int(n), so(p), so(k)) for ten, n, p, k in bang}
tb_pass = sum(v[1] for v in du_an.values()) / 8
tb_kc = sum(v[2] for v in du_an.values()) / 8
can += [("số dự án", "two of the eight projects"),
        ("TB 8 dự án", f"(Pass@1 {tb_pass:.1f}%, KC@1 {tb_kc:.1f}%)")]
assert f"{tb_pass:.1f}" == "73.5" and f"{tb_kc:.1f}" == "31.3", "TB 8 dự án lệch số in trong bài"

kc_docx, kc_alg = du_an["python-docx"][2], du_an["Algorand SDK"][2]
hang = sorted(du_an, key=lambda t: -du_an[t][2])
thu = ["first", "second", "third", "fourth"]
can += [("KC bài gốc 2 dự án", f"{kc_docx:.1f}% (python-docx) and {kc_alg:.1f}% (Algorand SDK)"),
        ("thứ hạng", f"(Algorand SDK), {thu[hang.index('python-docx')]} and {thu[hang.index('Algorand SDK')]} of eight"),
        ("instance TH của 2 dự án", f"of their {du_an['python-docx'][0] + du_an['Algorand SDK'][0]} Target-hidden")]

# So với nhánh A của nhóm
m = re.search(r"\*\*Gộp 2 dự án\*\* [^|]*\| ([\d.]+)% / ([\d.]+)% \| ([\d.]+)% / ([\d.]+)% \(n = (\d+)\) \| "
              r"([\d.]+)% / ([\d.]+)% \(n = (\d+)\) \|", dc)
n_docx = int(re.search(r"\| python-docx \| [^|]+\| [^|]+\(n = (\d+)\)", dc)[1])
n_alg = int(re.search(r"\| Algorand SDK \| [^|]+\| [^|]+\(n = (\d+)\)", dc)[1])
gop = (n_docx * kc_docx + n_alg * kc_alg) / (n_docx + n_alg)
assert f"{gop:.1f}" == m[2], f"gộp theo cỡ mẫu {gop:.1f} khác bảng {m[2]}"
pass_goc = (n_docx * du_an["python-docx"][1] + n_alg * du_an["Algorand SDK"][1]) / (n_docx + n_alg)
assert f"{pass_goc:.1f}" == m[1], f"Pass gộp {pass_goc:.1f} khác bảng {m[1]}"
e1 = (W.parents[1] / "results/E1/README.md").read_text(encoding="utf-8")
can += [("cỡ mẫu", "a seeded sample of 180 of their" if int(m[5]) == 180 and re.search(r"180 instance.*seed \d+", e1) else "<cỡ mẫu khác 180 hoặc không có seed>"),
        ("KC gộp bài gốc", f"or {gop:.1f}% weighted by our sample"),
        ("KC nhánh A", f"Arm A reaches {m[4]}% in run 1 and {m[7]}% in run 2"),
        ("Pass nhánh A cao hơn", f"despite a higher Pass@1 ({m[3]}% vs. {pass_goc:.1f}%)" if float(m[3]) > pass_goc else "<Pass@1 không cao hơn>"),
        ("không so 47,8 với 31,3", f"Our {m[4]}% should therefore not be set against {tb_kc:.1f}%, an unweighted eight-project mean")]

# Kiểm bằng ảnh (kiem_hinh3.md): chênh lớn nhất giữa hai cách đọc
chenh = max(so(x) for x in re.findall(r"\| ([\d,]+) điểm \|", h3))
can += [("chênh ảnh/vector", f"agrees within {chenh:.1f} points")]

# Phiên bản
can += [("phiên bản nhóm", "Codex CLI 0.161.0 with gpt-6.1-sol (high reasoning)"),
        ("phiên bản bài", "Codex CLI 0.157.1 with GPT-6 Sol")]
assert "Codex CLI 0.157.1 với GPT-6 Sol" in dc and "Codex 0.161.0 với gpt-6.1-sol" in dc

thieu = [(k, s) for k, s in can if s not in text]
for k, s in thieu:
    print(f"THIẾU ({k}): {s}")
print(f"{len(can) - len(thieu)}/{len(can)} số khớp")
sys.exit(1 if thieu else 0)
