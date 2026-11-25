"""E2: các ca test vẫn đạt trên code đúng nhưng không diệt được lỗi đã cài, và test lượt có lỗi
khác test lượt đối chứng ở đâu (diff mã test).

Phân tích này làm SAU khi đã xem kết quả E2, nằm ngoài giao thức (work/WS2-hien/e2-protocol.md):
chỉ là quan sát thăm dò.
Chạy: python3 work/WS1-hoang/phan-tich-ca/e2_chinh_test.py
"""
import difflib
import json
from common import ROOT, runs, code, mutants, short

T, C = runs("E2"), runs("E2ctrl")
MI = json.load(open(ROOT + "/results/E2/inputs/mutants.json"))
print("| Instance | Lỗi đã cài | Diệt lỗi: có lỗi / đối chứng | KC: có lỗi / đối chứng | Recall: có lỗi / đối chứng |")
print("|---|---|---|---|---|")
cases = []
for i in sorted(T):
    m = MI[i]
    kt, kc = mutants(T[i]).get(m["id"]), mutants(C[i]).get(m["id"])
    if kt != "failed" or T[i]["kill_complete"] != C[i]["kill_complete"]:
        esc = lambda t: t.replace("|", "\\|")
        bug = f"{m['operator']} `{m['file'].split('/')[-1]}:{m['start_line']}` `{esc(m['original'][:40])}` → `{esc(m['mutated'][:25])}`"
        print(f"| `{short(i)}` | {bug} | {'có' if kt == 'failed' else 'KHÔNG'} / {'có' if kc == 'failed' else 'không'} | "
              f"{T[i]['kill_complete']} / {C[i]['kill_complete']} | {T[i]['recall']:.2f} / {C[i]['recall']:.2f} |")
        if kt != "failed":
            cases.append(i)
print(f"\nKhông diệt lỗi đã cài ở lượt có lỗi: {len(cases)}/{len(T)}\n")
for i in cases:
    print(f"### `{short(i)}`: diff test đối chứng → test lượt có lỗi\n")
    print("```diff")
    a, b = code(C[i]).split("\n"), code(T[i]).split("\n")
    for line in difflib.unified_diff(a, b, "doi_chung", "co_loi", n=1, lineterm=""):
        print(line[:160])
    print("```\n")
