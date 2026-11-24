#!/usr/bin/env python3
"""WS7 · Việc 3: A+ khác A nhiều hơn mức hai lượt A tự khác nhau hay không (45 instance của Aplus2).

Chỉ đọc instances.jsonl của 4 lượt, trên cùng 45 instance:
    A1  = results/E1/runs/E1-A-*/*/th/          (A lượt 1)
    A2  = results/E1r2/runs/E1r2-A-*/*/th/      (A lượt 2)
    P1  = results/Aplus2/runs/Aplus2-*/*/th/    (A+ lượt 1)
    P2  = results/Aplus2r2/runs/Aplus2r2-*/*/th/ (A+ lượt 2)
Thư viện chuẩn Python 3.

Chạy từ thư mục gốc repo:
    python work/WS7-duy/aplus_vs_noise.py          # in bảng, cập nhật phần bảng trong aplus_vs_noise.md
    python work/WS7-duy/aplus_vs_noise.py --check  # kiểm tra aplus_vs_noise.md khớp số chạy ra

Định nghĩa: xem aplus_vs_noise.md, mục "Định nghĩa".
"""
import glob
import json
import math
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
BEGIN, END = "<!-- BEGIN aplus_vs_noise.py -->", "<!-- END aplus_vs_noise.py -->"
RUNS = {  # tên lượt -> mẫu đường dẫn
    "A1": "results/E1/runs/E1-A-*/*/th/instances.jsonl",
    "A2": "results/E1r2/runs/E1r2-A-*/*/th/instances.jsonl",
    "P1": "results/Aplus2/runs/Aplus2-*/*/th/instances.jsonl",
    "P2": "results/Aplus2r2/runs/Aplus2r2-*/*/th/instances.jsonl",
}
NAME = {"A1": "A lượt 1", "A2": "A lượt 2", "P1": "A+ lượt 1", "P2": "A+ lượt 2"}
METRICS = {"Pass": "passed", "KC": "kill_complete"}
# Ba cách chia 4 lượt thành 2 cặp. Cặp đầu tiên của mỗi cách là "cùng nhánh" theo thiết kế thật.
PAIRINGS = [(("A1", "A2"), ("P1", "P2")), (("A1", "P1"), ("A2", "P2")), (("A1", "P2"), ("A2", "P1"))]
NPERM, SEED = 100_000, 20261124
# quota_events.tsv: dòng kind = quota là instance bị chặn hạn mức giữa chừng rồi sinh lại
QUOTA = {"A1": ("results/E1/quota_events.tsv", "E1-A-"), "A2": ("results/E1r2/quota_events.tsv", "E1r2-A-"),
         "P1": ("results/Aplus2/quota_events.tsv", "Aplus2-"), "P2": ("results/Aplus2r2/quota_events.tsv", "Aplus2r2-")}


def regenerated():
    """run -> tập instance bị chặn hạn mức rồi sinh lại ở lượt đó."""
    out = {}
    for run, (path, prefix) in QUOTA.items():
        out[run] = set()
        p = ROOT / path
        if not p.exists():
            continue
        lines = open(p, encoding="utf-8").read().splitlines()
        head = lines[0].split("\t")
        for line in lines[1:]:
            row = dict(zip(head, line.split("\t")))
            if row.get("kind") == "quota" and row.get("label", "").startswith(prefix):
                out[run].add(row["instance_id"])
    return out


def load():
    data = {}
    for run, pat in RUNS.items():
        d = {}
        files = sorted(glob.glob(str(ROOT / pat)))
        if not files:
            sys.exit(f"không thấy {pat}")
        for p in files:
            for line in open(p, encoding="utf-8"):
                if line.strip():
                    r = json.loads(line)
                    if r["instance_id"] in d:
                        sys.exit(f"instance trùng trong {run}: {r['instance_id']}")
                    d[r["instance_id"]] = r
        data[run] = d
    ids = sorted(data["P1"])
    if set(data["P2"]) != set(ids) or len(ids) != 45:
        sys.exit("A+ lượt 1 và lượt 2 phải có cùng 45 instance")
    for run in ("A1", "A2"):
        if not set(ids) <= set(data[run]):
            sys.exit(f"{run} thiếu instance của A+")
    for run in RUNS:
        for i in ids:
            r = data[run][i]
            if r.get("exclusion"):
                sys.exit(f"{run} {i}: exclusion = {r['exclusion']} (chưa có luật xử lý)")
    return data, ids


def val(data, run, i, field):
    return int(bool(data[run][i][field]))


def binom_two_sided(b, c):
    """McNemar chính xác hai phía: p = min(1, 2 P(X <= min(b, c))), X ~ Binom(b + c, 1/2)."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(math.comb(n, j) for j in range(k + 1)) / 2 ** n)


def disc(data, ids, x, y, field):
    """(chỉ x = 1, chỉ y = 1): số instance mà hai lượt khác nhau, theo chiều."""
    only_x = sum(1 for i in ids if val(data, x, i, field) == 1 and val(data, y, i, field) == 0)
    only_y = sum(1 for i in ids if val(data, x, i, field) == 0 and val(data, y, i, field) == 1)
    return only_x, only_y


def within(vec, pairing):
    """Số cặp khác nhau bên trong hai cặp của một cách chia (0, 1 hoặc 2) cho một instance."""
    return sum(vec[a] != vec[b] for a, b in pairing)


def perm_test(data, ids, field):
    """Kiểm định hoán vị trong từng instance.

    Giả thuyết không: 4 lượt của một instance là hoán đổi được (A+ không khác A ngoài nhiễu giữa các lượt).
    Thống kê W = tổng theo instance của số cặp khác nhau BÊN TRONG nhánh (A1–A2 và P1–P2).
    A+ khác A thật thì khác biệt dồn vào các cặp khác nhánh, W nhỏ hơn so với khi chia ngẫu nhiên.
    Dưới H0, mỗi instance nhận một trong 3 cách chia với xác suất 1/3. p một phía = P(W* <= W).
    """
    vecs = [{r: val(data, r, i, field) for r in RUNS} for i in ids]
    opts = [[within(v, p) for p in PAIRINGS] for v in vecs]
    w_obs = sum(o[0] for o in opts)
    informative = sum(1 for o in opts if len(set(o)) > 1)
    rng = random.Random(SEED)
    le = sum(1 for _ in range(NPERM) if sum(rng.choice(o) for o in opts) <= w_obs)
    expected = sum(sum(o) / 3 for o in opts)
    return w_obs, expected, (le + 1) / (NPERM + 1), informative


def project(i):
    return i.split("/")[0]


def build(data, ids, regen):
    L = []
    w = L.append
    projs = sorted({project(i) for i in ids})
    w(f"Mẫu: {len(ids)} instance (" + ", ".join(f"{p} {sum(project(i) == p for i in ids)}" for p in projs) + ").\n")

    w("### Bảng 1. Số instance đạt theo từng lượt\n")
    w("| Chỉ số | Phạm vi | A lượt 1 | A lượt 2 | A+ lượt 1 | A+ lượt 2 |")
    w("|---|---|---|---|---|---|")
    for m, f in METRICS.items():
        for scope in ["tất cả"] + projs:
            sel = ids if scope == "tất cả" else [i for i in ids if project(i) == scope]
            cells = [f"{sum(val(data, r, i, f) for i in sel)}/{len(sel)}" for r in RUNS]
            w(f"| {m} | {scope} | " + " | ".join(cells) + " |")
    w("")

    w("### Bảng 2. Số instance khác nhau giữa hai lượt (câu hỏi của TASK)\n")
    w("Cột \"chỉ X / chỉ Y\": số instance mà chỉ lượt X đạt / chỉ lượt Y đạt. p: McNemar chính xác hai phía, "
      "chỉ để đọc chiều, không phải phép so chính.\n")
    w("| Chỉ số | So | Loại | Khác nhau | Chỉ X / chỉ Y | p (McNemar) |")
    w("|---|---|---|---|---|---|")
    comps = [("A1", "A2", "nhiễu A"), ("P1", "P2", "nhiễu A+"),
             ("P1", "A1", "A+ so với A"), ("P1", "A2", "A+ so với A"),
             ("P2", "A1", "A+ so với A"), ("P2", "A2", "A+ so với A")]
    for m, f in METRICS.items():
        for x, y, kind in comps:
            ox, oy = disc(data, ids, x, y, f)
            w(f"| {m} | {NAME[x]} – {NAME[y]} | {kind} | {ox + oy}/{len(ids)} | {ox} / {oy} | {binom_two_sided(ox, oy):.3f} |")
    w("")

    w("### Bảng 3. Gộp: trung bình số instance khác nhau mỗi cặp lượt\n")
    w("| Chỉ số | Cùng nhánh (A1–A2, P1–P2), TB mỗi cặp | Khác nhánh (4 cặp A–A+), TB mỗi cặp | Khác nhánh − cùng nhánh |")
    w("|---|---|---|---|")
    for m, f in METRICS.items():
        wi = [sum(disc(data, ids, x, y, f)) for x, y in (("A1", "A2"), ("P1", "P2"))]
        be = [sum(disc(data, ids, x, y, f)) for x in ("P1", "P2") for y in ("A1", "A2")]
        mw, mb = sum(wi) / len(wi), sum(be) / len(be)
        w(f"| {m} | {mw:.2f} ({' và '.join(map(str, wi))}) | {mb:.2f} ({', '.join(map(str, be))}) | {mb - mw:+.2f} |")
    w("")

    w(f"### Bảng 4. Kiểm định hoán vị trong từng instance ({NPERM:,} lần, seed {SEED})\n".replace(",", "."))
    w("W = tổng số cặp khác nhau bên trong nhánh (A1–A2 cộng P1–P2) theo cách chia thật. "
      "Nếu A+ khác A thật, W phải nhỏ hơn kỳ vọng khi gán nhãn nhánh ngẫu nhiên. p một phía = P(W ngẫu nhiên ≤ W quan sát).\n")
    w("| Chỉ số | Phạm vi | W quan sát | W kỳ vọng dưới H0 | Instance có thông tin | p một phía |")
    w("|---|---|---|---|---|---|")
    for m, f in METRICS.items():
        for scope in ["tất cả"] + projs:
            sel = ids if scope == "tất cả" else [i for i in ids if project(i) == scope]
            wo, ex, p, inf = perm_test(data, sel, f)
            w(f"| {m} | {scope} | {wo} | {ex:.2f} | {inf} | {p:.3f} |")
    w("")

    w("### Bảng 5. Nhiễu của A+ có lớn hơn nhiễu của A không (cùng instance)\n")
    w("Mỗi instance: A dao động = A1 ≠ A2; A+ dao động = P1 ≠ P2. "
      "p: kiểm định dấu chính xác hai phía trên các instance chỉ một nhánh dao động.\n")
    w("| Chỉ số | Chỉ A+ dao động | Chỉ A dao động | Cả hai | p |")
    w("|---|---|---|---|---|")
    for m, f in METRICS.items():
        da = {i: val(data, "A1", i, f) != val(data, "A2", i, f) for i in ids}
        dp = {i: val(data, "P1", i, f) != val(data, "P2", i, f) for i in ids}
        op = sum(dp[i] and not da[i] for i in ids)
        oa = sum(da[i] and not dp[i] for i in ids)
        both = sum(da[i] and dp[i] for i in ids)
        w(f"| {m} | {op} | {oa} | {both} | {binom_two_sided(op, oa):.3f} |")
    w("")

    w("### Bảng 6. Chiều: A+ so với A, gộp 2 lượt mỗi nhánh\n")
    w("Mỗi instance: điểm A = A1 + A2, điểm A+ = P1 + P2 (0–2). "
      "p: kiểm định dấu chính xác hai phía trên các instance có điểm khác nhau.\n")
    w("| Chỉ số | Phạm vi | A+ > A | A+ < A | Bằng | Tỷ lệ A (TB 2 lượt) | Tỷ lệ A+ (TB 2 lượt) | p |")
    w("|---|---|---|---|---|---|---|---|")
    for m, f in METRICS.items():
        for scope in ["tất cả"] + projs:
            sel = ids if scope == "tất cả" else [i for i in ids if project(i) == scope]
            sa = {i: val(data, "A1", i, f) + val(data, "A2", i, f) for i in sel}
            sp = {i: val(data, "P1", i, f) + val(data, "P2", i, f) for i in sel}
            up = sum(sp[i] > sa[i] for i in sel)
            dn = sum(sp[i] < sa[i] for i in sel)
            ra, rp = sum(sa.values()) / (2 * len(sel)), sum(sp.values()) / (2 * len(sel))
            w(f"| {m} | {scope} | {up} | {dn} | {len(sel) - up - dn} | {100 * ra:.1f}% | {100 * rp:.1f}% "
              f"| {binom_two_sided(up, dn):.3f} |")
    w("")

    flagged = sorted({i for r in RUNS for i in regen[r] if i in set(ids)})
    w("### Bảng 7. Độ nhạy: bỏ instance bị chặn hạn mức rồi sinh lại ở bất kỳ lượt nào\n")
    w("Instance bị chặn rồi sinh lại (theo `quota_events.tsv`, dòng `kind = quota`): "
      + "; ".join(f"{NAME[r]}: {len([i for i in regen[r] if i in set(ids)])}" for r in RUNS)
      + f". Bỏ {len(flagged)} instance, còn {len(ids) - len(flagged)}.\n")
    keep = [i for i in ids if i not in flagged]
    w("| Chỉ số | Nhiễu A (A1–A2) | Nhiễu A+ (P1–P2) | A+ lượt 1 – A lượt 1 | Chỉ A+ dao động / chỉ A dao động, p | A+ > A / A+ < A (gộp 2 lượt), p |")
    w("|---|---|---|---|---|---|")
    for m, f in METRICS.items():
        a = sum(disc(data, keep, "A1", "A2", f))
        pp = sum(disc(data, keep, "P1", "P2", f))
        pa = sum(disc(data, keep, "P1", "A1", f))
        da = {i: val(data, "A1", i, f) != val(data, "A2", i, f) for i in keep}
        dp = {i: val(data, "P1", i, f) != val(data, "P2", i, f) for i in keep}
        op, oa = sum(dp[i] and not da[i] for i in keep), sum(da[i] and not dp[i] for i in keep)
        up = sum(val(data, "P1", i, f) + val(data, "P2", i, f) > val(data, "A1", i, f) + val(data, "A2", i, f) for i in keep)
        dn = sum(val(data, "P1", i, f) + val(data, "P2", i, f) < val(data, "A1", i, f) + val(data, "A2", i, f) for i in keep)
        n = len(keep)
        w(f"| {m} | {a}/{n} | {pp}/{n} | {pa}/{n} | {op} / {oa}, {binom_two_sided(op, oa):.3f} | {up} / {dn}, {binom_two_sided(up, dn):.3f} |")
    w("")

    w("### Bảng 8. Instance có kết quả không ổn định (khác nhau ở ít nhất một trong 4 lượt)\n")
    w("Thứ tự cột: A1 A2 P1 P2 (1 = đạt). Cột cuối: lượt mà instance bị chặn hạn mức rồi sinh lại.\n")
    w("| Instance | Pass | KC | Sinh lại |")
    w("|---|---|---|---|")
    for i in ids:
        pv = "".join(str(val(data, r, i, "passed")) for r in RUNS)
        kv = "".join(str(val(data, r, i, "kill_complete")) for r in RUNS)
        if len(set(pv)) > 1 or len(set(kv)) > 1:
            rg = ", ".join(r for r in RUNS if i in regen[r]) or "–"
            w(f"| `{i}` | {pv} | {kv} | {rg} |")
    w("")
    return "\n".join(L)


def main():
    data, ids = load()
    body = build(data, ids, regenerated())
    print(body)
    md = OUT / "aplus_vs_noise.md"
    text = md.read_text(encoding="utf-8") if md.exists() else f"{BEGIN}\n{END}\n"
    new = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: f"{BEGIN}\n{body}{END}", text, flags=re.S)
    if "--check" in sys.argv:
        ok = new == text
        print("aplus_vs_noise.md khớp số chạy ra" if ok else "aplus_vs_noise.md KHÔNG khớp; chạy lại không có --check")
        sys.exit(0 if ok else 1)
    md.write_text(new, encoding="utf-8")


if __name__ == "__main__":
    main()
