"""Cổng 2 cho algorand-sdk: kiểm tĩnh chỉ phát hiện, đo như bộ phân loại (ghi trước ở README, commit 7c5b759).

  python3 -B work/WS1-hoang/quan_sat/cong2_algorand.py     (chạy từ gốc repo)

R1 lap_path: URL gốc của client chứa /v2, hoặc getRequestUrl( đứng trước .execute( trong cùng file.
R2 mac_dinh_setter: Examples có cột mang false/0 ở dòng mà path không chứa <cột>=, và code gọi setter camelCase
   của cột mà không có `if` nào nhắc tới biến truyền vào setter. Ghi cong2_algorand.md.
"""
import glob, json, re
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
W = "work/WS1-hoang"
GROUPS = {
    "E1": ["results/E1/runs/*algorand-sdk*/algorand-sdk/th", "results/E1r2/runs/*algorand-sdk*/algorand-sdk/th"],
    "A+": ["results/Aplus/runs/*algorand-sdk*/algorand-sdk/th", "results/Aplus2/runs/*algorand-sdk*/algorand-sdk/th",
           "results/Aplus2r2/runs/*algorand-sdk*/algorand-sdk/th"],
    "E2, E2ctrl": ["results/E2/runs/*algorand-sdk*/algorand-sdk/th", "results/E2ctrl/runs/*algorand-sdk*/algorand-sdk/th"],
    "y-kien-1-2": [f"{W}/y-kien-1-2/runs/*algorand-sdk*/algorand-sdk/th"],
    "y1-mo-rong": [f"{W}/y1-mo-rong/runs/*algorand-sdk*/algorand-sdk/th"],
}
SC = {}
for l in open(ROOT / "results/E1/inputs/A-algorand-sdk.tasks.jsonl"):
    t = json.loads(l)
    SC[t["instance_id"]] = t["requirement"]["scenario"]["gherkin"]


def examples(g):
    rows = [[c.strip() for c in ln.strip().strip("|").split("|")] for ln in g.splitlines() if ln.strip().startswith("|")]
    if not rows:
        return []
    head = rows[0]
    return [dict(zip(head, r)) for r in rows[1:] if len(r) == len(head) and r != head]


def camel(c):
    p = re.split(r"[-_ ]+", c)
    return p[0] + "".join(x[:1].upper() + x[1:] for x in p[1:])


def r1(code):
    if re.search(r'new\s+(Algod|Indexer)Client\(\s*"[^"]*/v2', code):
        return True
    i, j = code.find("getRequestUrl("), code.rfind(".execute(")
    return i != -1 and j != -1 and i < j


def r2(code, sc, can_path=False):
    for ex in examples(sc):
        if can_path and "path" not in ex:  # bản sửa sau khi xem số (R2b): chỉ áp cho scenario có cột path
            continue
        path = ex.get("path", "")
        for col, v in ex.items():
            if col == "path" or v not in ("false", "0") or f"{col}=" in path:
                continue
            for m in re.finditer(r"\." + re.escape(camel(col)) + r"\(([^;]*?)\)\s*[;.)]", code):
                var = re.findall(r"[A-Za-z_]\w*", m.group(1))
                var = [x for x in var if x not in ("Boolean", "Long", "Integer", "valueOf", "parseBoolean", "parseLong", "parseInt", "String")]
                guarded = any(re.search(r"\bif\s*\(.*\b" + re.escape(x) + r"\b", code) for x in var)
                if var and not guarded:
                    return True
    return False


def that(err):
    if re.search(r"[?&][\w-]+=(false|0)\b", err):
        return "gia_tri_mac_dinh_thua"
    if re.search(r"(/v2/[^\"\s\]]*)\1", err) or "/v2/v2/" in err:
        return "lap_path"
    if re.search(r'expected: "|!=', err):
        return "url_khac"
    return "khac"


res = defaultdict(Counter)
for g, ps in GROUPS.items():
    for p in ps:
        for d in glob.glob(str(ROOT / p)):
            d = Path(d)
            E = {json.loads(l)["item_id"]: json.loads(l) for l in open(d / "exec.jsonl")}
            code = {}
            for l in open(d / "predictions.norm.jsonl"):
                n = json.loads(l)
                code[n["instance_id"]] = "\n".join(f.get("code") or "" for f in n.get("produced_files") or [])
            for l in open(d / "instances.jsonl"):
                r = json.loads(l); iid = r["instance_id"]; c = code.get(iid, "")
                a, b = r1(c), r2(c, SC.get(iid, ""))
                b2 = r2(c, SC.get(iid, ""), can_path=True)
                ok = r.get("outcome") == "pass"
                if ok:
                    res[g]["dat"] += 1; res[g]["dat_bao"] += a or b; res[g]["dat_r1"] += a; res[g]["dat_r2"] += b
                    res[g]["dat_bao2"] += a or b2
                else:
                    bad = [s for s in (E.get(iid) or {}).get("per_step") or [] if s.get("result") == "failed"]
                    t = that(str(bad[0].get("error")) if bad else "")
                    res[g]["truot"] += 1; res[g]["truot_bao"] += a or b
                    res[g][f"t:{t}"] += 1; res[g][f"t:{t}:bao"] += a or b
                    res[g]["truot_r1"] += a; res[g]["truot_r2"] += b
                    res[g]["truot_bao2"] += a or b2
T = Counter()
for c in res.values():
    T.update(c)
res["**Tổng**"] = T
L = ["# Cổng 2 cho algorand-sdk: kiểm tĩnh chỉ phát hiện", "",
     "Sinh bởi `cong2_algorand.py`. Cách đo ghi trước ở README (commit 7c5b759). Chỉ mô tả.", "",
     "| Nhóm | Lượt trượt | bị báo (R1 / R2) | Lượt đạt | báo nhầm (R1 / R2) |", "|---|---|---|---|---|"]
for g, c in res.items():
    L.append(f"| {g} | {c['truot']} | {c['truot_bao']} ({c['truot_r1']} / {c['truot_r2']}) | {c['dat']} | {c['dat_bao']} ({c['dat_r1']} / {c['dat_r2']}) |")
L += ["", "## Bản sửa sau khi xem số (R2b, không phải kết quả ghi trước)", "",
      "R2 báo nhầm ở các scenario không có cột `path` (ví dụ `feetest`, `transactions`: cột fee = 0 không liên quan tới URL) "
      "và ở test có điều kiện bảo vệ mà regex không nhận ra. R2b chỉ áp R2 cho scenario có cột `path`.", "",
      "| Nhóm | Lượt trượt bị báo (R1 hoặc R2b) | Lượt đạt bị báo nhầm (R1 hoặc R2b) |", "|---|---|---|"]
for g, c in res.items():
    L.append(f"| {g} | {c['truot_bao2']}/{c['truot']} | {c['dat_bao2']}/{c['dat']} |")
L += ["", "## Theo nhóm lỗi thật của lượt trượt (tổng)", "", "| Nhóm lỗi | Lượt | bị báo |", "|---|---|---|"]
for t in ("gia_tri_mac_dinh_thua", "lap_path", "url_khac", "khac"):
    L.append(f"| {t} | {T[f't:{t}']} | {T[f't:{t}:bao']} |")
(HERE / "cong2_algorand.md").write_text("\n".join(L) + "\n")
print("\n".join(L))
