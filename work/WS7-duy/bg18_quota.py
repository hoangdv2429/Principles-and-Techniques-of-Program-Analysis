"""BG-18: đếm instance A+ lượt 2 (Aplus2r2) bị chặn hạn mức rồi sinh lại.

Chạy từ gốc repo: python3 -I work/WS7-duy/bg18_quota.py
Chỉ dùng thư viện chuẩn. Đọc quota_events.tsv, gen_status.json, run_agent.log.
Ba nguồn độc lập phải cho cùng một số; không khớp thì thoát với mã 1.
"""
import csv, glob, json, os, re, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
D = os.path.join(ROOT, "results", "Aplus2r2")

rows = list(csv.DictReader(open(os.path.join(D, "quota_events.tsv"), encoding="utf-8"), delimiter="\t"))
quota = [r for r in rows if r["kind"] == "quota"]
inst = sorted({r["instance_id"] for r in quota})

regen = 0
total = 0
for f in sorted(glob.glob(os.path.join(D, "*.run_agent.log"))):
    for line in open(f, encoding="utf-8"):
        m = re.match(r"# \S+ round (\d+) .*?; (\d+) instance\(s\) to generate", line)
        if m:
            if m.group(1) == "1":
                total += int(m.group(2))
            else:
                regen += int(m.group(2))

status = [json.load(open(f, encoding="utf-8")) for f in sorted(glob.glob(os.path.join(D, "*.gen_status.json")))]
n_status = sum(s["n"] for s in status)
multi = sum(1 for s in status if s["rounds"] > 1)

print(f"quota_events.tsv: {len(quota)} dòng quota, {len(inst)} instance khác nhau")
for i in inst:
    print("  ", i)
print(f"run_agent.log: vòng 1 sinh {total} instance, vòng 2 sinh lại {regen}")
print(f"gen_status.json: n = {n_status}, số project có vòng 2 = {multi}")
if len(quota) == len(inst) == regen:
    print(f"KHỚP: {regen}/{n_status} instance bị chặn hạn mức rồi sinh lại")
else:
    print("KHÔNG KHỚP giữa các nguồn")
    sys.exit(1)
