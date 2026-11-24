"""E1: phiên sinh test có chạy thử test trong workspace trước khi nộp không, và liên hệ với kết quả chấm.

Hai bước:
  trich  Chỉ chạy được trên máy chính (nơi có codex-home/sessions). Đọc log phiên Codex của E1 và E1r2,
         ghép mỗi phiên với instance qua results/E1*/E1*-*.run_agent.log, ghi phien_chay_thu.tsv.
         Bảng chỉ có cờ đếm và tên file phiên; không chép nội dung phiên, lệnh, mã tài khoản.
  dem    Ai cũng chạy được. Ghép phien_chay_thu.tsv với results/E1*/runs/*/*/th/instances.jsonl,
         in bảng đếm và ghi chay_thu.md.

Định nghĩa (một instance = một lượt sinh, lấy phiên cuối cùng của workspace đó):
  thu_chay   Phiên có gọi lệnh chạy test: `behave` (kể cả --dry-run) hoặc `mvn ... test` (không tính test-compile).
  chay_duoc  Đầu ra công cụ trong phiên cho thấy test đã thực sự chạy:
             behave in "N scenario(s) passed, M failed[, K error]" với N + M + K >= 1;
             Maven in "Tests run: T, ..., Skipped: S" với T - S >= 1.
             Chạy --dry-run không tính là chạy được.

Dùng (từ bất kỳ đâu):
  python3 -B work/WS1-hoang/phan-tich-ca/chay_thu.py trich [--codex-home ~/work/codex-home]
  python3 -B work/WS1-hoang/phan-tich-ca/chay_thu.py dem
"""
import argparse
import collections
import csv
import glob
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "AGENTS.md").exists())
TSV = HERE / "phien_chay_thu.tsv"
MD = HERE / "chay_thu.md"
EXPS = ("E1", "E1r2")
COLS = ["thi_nghiem", "nhanh", "project", "instance_id", "so_phien", "phien_cuoi", "thu_chay", "chay_duoc"]

# Lệnh trong phiên: công cụ exec của Codex gọi tools.exec_command({cmd:"..."}); bản cũ dùng JSON {"cmd": "..."}.
CMD = re.compile(r'cmd\s*:\s*"((?:[^"\\]|\\.)*)"|"cmd"\s*:\s*"((?:[^"\\]|\\.)*)"|cmd\s*:\s*`([^`]*)`')
TRY = re.compile(r'(python3?\s+(-B\s+)?-m\s+behave\b|(^|[\s;&|(])behave\s|(^|[\s;&|(])mvn\s[^|;&]*\btest\b(?!-compile))')
BEHAVE = re.compile(r'(\d+) scenarios? passed, (\d+) failed(?:, (\d+) error)?')
MAVEN = re.compile(r'Tests run: (\d+), Failures: \d+, Errors: \d+, Skipped: (\d+)')
# Dòng instance trong run_agent.log có thể dính sau thanh tiến độ của zstd, nên không neo đầu dòng.
LOG_ITEM = re.compile(r'\[(\d+)\] ((?:python-docx|algorand-sdk)/\S+:\d+)\s*$')
LOG_EXIT = re.compile(r'\[(\d+)\] exit .*log \S*r2t-work/(\S+)/workspaces/(\d+)\.log')
CWD = re.compile(r'r2t-work/((E1r2|E1)/gen/(A|B)/[^/]+)/workspaces/(\d+)$')


def ws_to_instance():
    """('E1/gen/B/python-docx-c01', 3) -> instance_id, theo run_agent.log của từng chunk."""
    m = {}
    for exp in EXPS:
        for f in sorted(glob.glob(str(ROOT / f"results/{exp}/{exp}-*.run_agent.log"))):
            cur = {}
            for line in open(f, encoding="utf-8", errors="replace"):
                a = LOG_ITEM.search(line)
                if a:
                    cur[int(a.group(1))] = a.group(2)
                b = LOG_EXIT.search(line)
                if b and int(b.group(1)) in cur:
                    m[(b.group(2), int(b.group(3)))] = cur[int(b.group(1))]
    return m


def read_session(path):
    """Trả về (chunk, ws, timestamp, thu_chay, chay_duoc) hoặc None nếu không phải phiên sinh test E1."""
    with open(path, encoding="utf-8") as fh:
        meta = json.loads(fh.readline())["payload"]
        mm = CWD.search(meta.get("cwd", ""))
        if not mm:
            return None
        tried = ran = False
        for line in fh:
            p = json.loads(line).get("payload", {})
            t = p.get("type")
            if t in ("custom_tool_call", "function_call"):
                s = p.get("input") or p.get("arguments") or ""
                for g in CMD.finditer(s):
                    if TRY.search(next(x for x in g.groups() if x is not None)):
                        tried = True
            elif t in ("custom_tool_call_output", "function_call_output"):
                o = p.get("output")
                o = o if isinstance(o, str) else json.dumps(o)
                for a, b, c in BEHAVE.findall(o):
                    if int(a) + int(b) + int(c or 0) >= 1:
                        ran = True
                for total, skipped in MAVEN.findall(o):
                    if int(total) - int(skipped) >= 1:
                        ran = True
    return mm.group(1), int(mm.group(4)), meta.get("timestamp", ""), tried, ran


def trich(codex_home):
    ses_dir = Path(codex_home) / "sessions"
    if not ses_dir.is_dir():
        sys.exit(f"Không thấy {ses_dir}. Bước trich chỉ chạy trên máy chính; máy khác dùng bước dem.")
    ws = ws_to_instance()
    by_ws = collections.defaultdict(list)
    for f in sorted(ses_dir.rglob("rollout-*.jsonl")):
        r = read_session(f)
        if r:
            by_ws[(r[0], r[1])].append((r[2], f.name, r[3], r[4]))
    rows, unmapped = [], []
    for key, ss in sorted(by_ws.items()):
        if key not in ws:
            unmapped.append(key)
            continue
        ss.sort()
        ts, name, tried, ran = ss[-1]
        exp, _, br, _chunk = key[0].split("/")
        iid = ws[key]
        rows.append(dict(thi_nghiem=exp, nhanh=br, project=iid.split("/")[0], instance_id=iid,
                         so_phien=len(ss), phien_cuoi=name, thu_chay=int(tried), chay_duoc=int(ran)))
    rows.sort(key=lambda r: (r["thi_nghiem"], r["nhanh"], r["instance_id"]))
    with open(TSV, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, COLS, delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"Ghi {len(rows)} dòng vào {TSV.relative_to(ROOT)}; workspace không ghép được: {len(unmapped)}")
    for k in unmapped:
        print("  không ghép được:", k)


def load_results():
    out = {}
    for exp in EXPS:
        for f in glob.glob(str(ROOT / f"results/{exp}/runs/*/*/th/instances.jsonl")):
            br = Path(f).parts[-4].split("-")[1]
            for line in open(f, encoding="utf-8"):
                r = json.loads(line)
                out[(exp, br, r["instance_id"])] = r
    return out


def dem():
    if not TSV.exists():
        sys.exit(f"Chưa có {TSV.name}: chạy bước trich trên máy chính trước.")
    rows = list(csv.DictReader(open(TSV, encoding="utf-8"), delimiter="\t"))
    res = load_results()
    seen = set()
    c = collections.Counter()
    for r in rows:
        key = (r["thi_nghiem"], r["nhanh"], r["instance_id"])
        rec = res[key]  # KeyError nếu TSV có instance lạ
        seen.add(key)
        ok = "đạt" if rec["passed"] else "trượt"
        c[(r["nhanh"], r["project"], "chạy được" if r["chay_duoc"] == "1" else "không chạy", ok)] += 1
        c[(r["nhanh"], r["project"], "thử", r["thu_chay"])] += 1
    missing = sorted(k for k in res if k not in seen)
    assert not missing, f"{len(missing)} instance chưa có trong TSV: {missing[:5]}"

    def n(br, proj=None, run=None, ok=None):
        return sum(v for k, v in c.items() if len(k) == 4 and k[2] != "thử" and k[0] == br
                   and (proj is None or k[1] == proj) and (run is None or k[2] == run) and (ok is None or k[3] == ok))

    lines = ["# E1: phiên sinh test có chạy thử test không",
             "",
             "Sinh bởi `chay_thu.py dem` từ `phien_chay_thu.tsv` và `results/E1*/runs/*/*/th/instances.jsonl`. Không sửa tay.",
             "Gộp E1 và E1r2. Định nghĩa \"chạy được\" và \"thử chạy\": xem đầu file `chay_thu.py`.",
             "",
             "| Nhánh | Project | Lượt | Chạy được: đạt / tổng | Không chạy: đạt / tổng | Có thử chạy |",
             "|---|---|---|---|---|---|"]
    for br in ("A", "B"):
        for proj in ("python-docx", "algorand-sdk"):
            ran, ran_ok = n(br, proj, "chạy được"), n(br, proj, "chạy được", "đạt")
            no, no_ok = n(br, proj, "không chạy"), n(br, proj, "không chạy", "đạt")
            tried = c[(br, proj, "thử", "1")]
            lines.append(f"| {br} | {proj} | {ran + no} | {ran_ok} / {ran} | {no_ok} / {no} | {tried} |")
    b_fail = n("B", ok="trượt")
    b_fail_norun = n("B", run="không chạy", ok="trượt")
    lines += ["",
              "Số dùng trên slide:",
              f"- Nhánh B, phiên có chạy được test: {n('B', run='chạy được', ok='đạt')}/{n('B', run='chạy được')} đạt khi chấm.",
              f"- Nhánh B, lượt trượt: {b_fail_norun}/{b_fail} là phiên không chạy được test.",
              f"- Nhánh A, python-docx: {n('A', 'python-docx', 'chạy được')}/{n('A', 'python-docx')} phiên chạy được test.",
              f"- Nhánh A, algorand-sdk: {n('A', 'algorand-sdk', 'chạy được')}/{n('A', 'algorand-sdk')} phiên chạy được test.",
              "",
              "Đọc: đây là quan sát, không phải thí nghiệm. Phiên tự chọn có chạy thử hay không, nên không suy ra quan hệ nhân quả."]
    MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    t = sub.add_parser("trich")
    default_home = os.environ.get("CODEX_HOME") or (ROOT / "codex-home" if (ROOT / "codex-home").is_dir()
                                                   else Path.home() / "work" / "codex-home")
    t.add_argument("--codex-home", default=str(default_home))
    sub.add_parser("dem")
    a = ap.parse_args()
    trich(a.codex_home) if a.cmd == "trich" else dem()


if __name__ == "__main__":
    main()
