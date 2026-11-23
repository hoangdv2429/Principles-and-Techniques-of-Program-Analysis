"""Đóng gói ca trượt E2 để gán nhãn mù lượt (giao thức E2 mục 4.1; TASK WS7 Việc 5).

Người làm: Lê Hoàng Duy (WS7). Viết với Claude Code, Duy duyệt.

Lệnh:

    # hàm hash (thử bằng vector của Hoàng)
    python work/WS7-duy/e2_pack.py selftest

    # sinh seed và salt, ghi ra file ngoài repo kèm một bản sao lưu; chỉ in hash
    python work/WS7-duy/e2_pack.py gen-secret --out <file ngoài repo> --backup <file ngoài repo>

    # hash của file bí mật (seed:salt) hoặc của một file bất kỳ (đổi CRLF -> LF trước)
    python work/WS7-duy/e2_pack.py hash-secret <file bí mật>
    python work/WS7-duy/e2_pack.py hash-file <file>

    # đóng gói E2 (sau khi đã push e2-seed.sha256 và e2_pack.sha256)
    python work/WS7-duy/e2_pack.py pack \
        --treat results/E2 --treat-prefix E2- \
        --ctrl results/E2ctrl --ctrl-prefix E2ctrl- \
        --secret <file bí mật> --seed-hash work/WS7-duy/e2-seed.sha256 \
        --out work/WS7-duy/e2-goi --key-out <file ngoài repo>/e2-key.csv

    # thử trên E1 (coi E1 là "treat", E1r2 là "ctrl"), 180 instance, diff mutant giả
    python work/WS7-duy/e2_pack.py pack \
        --treat results/E1 --treat-prefix E1-A- \
        --ctrl results/E1r2 --ctrl-prefix E1r2-A- \
        --all-instances --fake-diff --tasks 'results/E1/inputs/A-*.tasks.jsonl' \
        --secret <file thử> --out <thư mục tạm> --key-out <thư mục tạm>/key.csv

    # quét gói (mục 4.1 bước 6)
    python work/WS7-duy/e2_pack.py scan work/WS7-duy/e2-goi [--forbid TỪ ...]

Danh sách ca cần gán nhãn lấy bằng chính hàm của `work/WS2-hien/e2_analysis.py`
(`load_sample`, `load_run`, `needs_label`), nên khớp mục "Ca cần gán nhãn" của bước thống kê
chưa có nhãn. Lệnh `pack` không in số ca theo lượt, chỉ in tổng.

Trộn (mục 4.1 bước 3): sắp các ca theo (instance_id, lượt), lượt là `treat` hoặc `ctrl`;
trộn bằng `random.Random(R)`, với R là số nguyên lớn từ SHA-512 của "e2_pack-shuffle:<seed>:<salt>"
(khác SHA-256 đã công bố, nên hash công khai không lộ thứ tự); rồi đánh mã E2L-001, E2L-002, ...
theo thứ tự sau khi trộn.
"""

import argparse
import csv
import glob
import hashlib
import io
import json
import os
import random
import re
import secrets
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "work", "WS2-hien"))
import e2_analysis as ea  # noqa: E402

BBUGGY = os.path.join(ROOT, "results", "E2", "inputs", "Bbuggy.tasks.jsonl")
LABEL_COLS = ["ma_an", "nhan", "c2_khop_mutant", "c3_trai_yeu_cau", "lo_luot",
              "giai_thich", "bang_chung", "de_xuat_boi", "duyet_boi"]  # giao thức mục 4.2
SELFTEST = (255, "00112233445566778899aabbccddeeff",
            "f017314d5901deb183797a8f7d45a7b775e6f173fa69b89ed5669f1d87730107")
CODE_PREFIX = "E2L-"


class PackError(Exception):
    pass


# ---------------------------------------------------------------- seed, hash

def secret_hash(seed, salt):
    """SHA-256 của chuỗi "<seed thập phân>:<salt>", không xuống dòng (mục 4.1 bước 1)."""
    return hashlib.sha256(f"{seed}:{salt}".encode()).hexdigest()


def file_hash(path):
    """SHA-256 sau khi đổi CRLF thành LF (giống lệnh hash nhãn ở giao thức mục 4.2)."""
    with open(path, "rb") as f:
        return hashlib.sha256(f.read().replace(b"\r\n", b"\n")).hexdigest()


def read_secret(path):
    with open(path, encoding="ascii") as f:
        text = f.read().strip()
    m = re.fullmatch(r"(\d+):([0-9a-f]{32})", text)
    if not m:
        raise PackError(f"{path}: cần đúng một dòng dạng <seed thập phân>:<salt 32 hex>")
    return int(m.group(1)), m.group(2)


def inside_repo(path):
    p = os.path.realpath(path)
    return p == ROOT or p.startswith(ROOT + os.sep)


def cmd_selftest(_args):
    seed, salt, want = SELFTEST
    got = secret_hash(seed, salt)
    print(f"seed={seed} salt={salt}\n  ra   {got}\n  cần  {want}")
    if got != want:
        raise PackError("hàm hash không khớp vector thử")
    print("khớp")


def cmd_gen_secret(args):
    for p in (args.out, args.backup):
        if inside_repo(p):
            raise PackError(f"{p} nằm trong repo; file bí mật phải ở ngoài repo")
        if os.path.exists(p):
            raise PackError(f"{p} đã có; không ghi đè")
    if os.path.realpath(args.out) == os.path.realpath(args.backup):
        raise PackError("bản sao lưu phải là file khác")
    seed, salt = secrets.randbits(128), secrets.token_hex(16)
    for p in (args.out, args.backup):
        os.makedirs(os.path.dirname(os.path.abspath(p)), exist_ok=True)
        fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="ascii", newline="\n") as f:
            f.write(f"{seed}:{salt}\n")
    for p in (args.out, args.backup):  # đọc lại để chắc hai bản giống nhau
        if read_secret(p) != (seed, salt):
            raise PackError(f"đọc lại {p} không khớp")
    print(secret_hash(seed, salt))


def cmd_hash_secret(args):
    print(secret_hash(*read_secret(args.file)))


def cmd_hash_file(args):
    print(file_hash(args.file))


# ---------------------------------------------------------------- làm sạch (S4)

# Chỉ xoá dấu vết của lượt chấm; giữ nguyên assertion, giá trị mong đợi, giá trị thực tế.
SCRUB = [
    # ngày giờ chấm (Maven "Finished at", ISO có giờ), chỉ năm 2025 trở đi để không đụng dữ liệu test cũ
    (re.compile(r"\b20(?:2[5-9]|[3-9]\d)-\d\d-\d\d(?:[T ]\d\d:\d\d(?::\d\d(?:[.,]\d+)?)?)?"
                r"(?:Z|[+-]\d\d:?\d\d)?"), "<ngày-giờ>"),
    (re.compile(r"datetime\.datetime\(20(?:2[5-9]|[3-9]\d),[^)]*\)"), "datetime.datetime(<ngày-giờ>)"),
    # thời lượng
    (re.compile(r"(Total time:)\s+[\d.:]+(?:\s*(?:min|ms|s)\b)?"), r"\1 <thời-lượng>"),
    (re.compile(r"(Time elapsed:)\s*[\d.]+\s*s\b"), r"\1 <thời-lượng>"),
    (re.compile(r"\bTook\s+\d+min\s+[\d.]+s\b"), "Took <thời-lượng>"),
    (re.compile(r"\bin\s+\d+(?:\.\d+)?s\b(?=\s*=)"), "in <thời-lượng>"),  # pytest "== 1 failed in 0.12s =="
    # đường dẫn chứa tên lượt, thư mục run, thư mục nhà
    (re.compile(r"(?:/[^\s'\"]*)?/(?:runs|\.req2test|r2t-work)/[^\s'\":]*"), "<đường-dẫn>"),
    (re.compile(r"/home/[^\s'\":]*"), "<đường-dẫn>"),
    # tên run và tên lượt
    (re.compile(r"\b(?:E1r2|E1rep|E1|E2ctrl|E2|Aplus\w*)-[\w.-]+"), "<run>"),
    (re.compile(r"\b(?:Bbuggy|E2ctrl|E1r2)\b"), "<lượt>"),
]


def scrub(text):
    if text is None:
        return None
    for pat, rep in SCRUB:
        text = pat.sub(rep, text)
    return text


# Quét (mục 4.1 bước 6): mỗi mẫu là một dấu vết không được còn trong gói.
SCAN = [
    ("ngày giờ (2025+)", re.compile(r"\b20(?:2[5-9]|[3-9]\d)-\d\d-\d\d")),
    ("giờ hh:mm:ss", re.compile(r"\b\d\d:\d\d:\d\d\b")),
    ("datetime 2025+", re.compile(r"datetime\(20(?:2[5-9]|[3-9]\d)")),
    ("Finished at", re.compile(r"Finished at:\s*\d")),
    ("Total time", re.compile(r"Total time:\s*\d")),
    ("Time elapsed", re.compile(r"Time elapsed:\s*\d")),
    ("Took", re.compile(r"\bTook\s+\d")),
    ("tên run", re.compile(r"\b(?:E1r2|E1rep|E1|E2ctrl|E2|Aplus\w*)-[A-Za-z]")),
    ("Bbuggy", re.compile(r"bbuggy", re.I)),
    ("E2ctrl", re.compile(r"e2ctrl", re.I)),
    ("E1r2", re.compile(r"e1r2", re.I)),
    ("đường dẫn run", re.compile(r"/runs/|\.req2test|r2t-work|/home/")),
]


def scan_dir(path, extra=()):
    pats = list(SCAN) + [(f"từ cấm '{w}'", re.compile(re.escape(w), re.I)) for w in extra]
    hits = []
    for fp in sorted(glob.glob(os.path.join(path, "**", "*"), recursive=True)):
        if not os.path.isfile(fp):
            continue
        with open(fp, encoding="utf-8") as f:
            for n, line in enumerate(f, 1):
                for name, pat in pats:
                    if pat.search(line):
                        hits.append((os.path.relpath(fp, path), n, name, line.rstrip()[:160]))
    return hits


def cmd_scan(args):
    hits = scan_dir(args.dir, args.forbid or [])
    for fp, n, name, line in hits:
        print(f"{fp}:{n}: [{name}] {line}")
    nfiles = len([p for p in glob.glob(os.path.join(args.dir, "*")) if os.path.isfile(p)])
    print(f"quét {nfiles} file: {'ĐẠT' if not hits else f'KHÔNG ĐẠT ({len(hits)} dòng)'}")
    return 0 if not hits else 1


# ---------------------------------------------------------------- dữ liệu

def read_jsonl(path):
    return ea.read_jsonl(path)


def load_tasks(patterns):
    req = {}
    for pat in patterns:
        files = sorted(glob.glob(pat))
        if not files:
            raise PackError(f"không thấy file kịch bản {pat}")
        for p in files:
            for rec in read_jsonl(p):
                req.setdefault(rec["instance_id"], rec["requirement"])
    return req


def load_exec(root, prefix, ids):
    """exec.jsonl nối bằng item_id (giao thức mục 2)."""
    out = {}
    for d in sorted(glob.glob(os.path.join(root, "runs", prefix + "*", "*", "th"))):
        p = os.path.join(d, "exec.jsonl")
        for rec in read_jsonl(p) if os.path.exists(p) else []:
            iid = rec.get("item_id")
            if iid in ids:
                if iid in out:
                    raise PackError(f"item_id trùng trong exec.jsonl của một lượt: {iid}")
                out[iid] = rec
    return out


def load_preds(root, prefix, ids):
    out = {}
    for d in sorted(glob.glob(os.path.join(root, "runs", prefix + "*", "*", "th"))):
        p = os.path.join(d, "predictions.norm.jsonl")
        for rec in read_jsonl(p) if os.path.exists(p) else []:
            if rec.get("instance_id") in ids:
                out[rec["instance_id"]] = rec
    return out


def all_ids(root, prefix):
    ids = set()
    for d in glob.glob(os.path.join(root, "runs", prefix + "*", "*", "th")):
        p = os.path.join(d, "instances.jsonl")
        for rec in read_jsonl(p) if os.path.exists(p) else []:
            ids.add(rec["instance_id"])
    return ids


def fake_mutant(iid):
    return {"id": "gia-" + hashlib.sha256(iid.encode()).hexdigest()[:12], "operator": "Giả (chạy thử)",
            "file": "src/GIA.java", "start_line": 1, "original": "return x;", "mutated": "return null;"}


# ---------------------------------------------------------------- viết gói

def lang_of(iid):
    return "python" if iid.startswith("python-docx/") else "java"


def fence(text, lang=""):
    text = text if text is not None else ""
    ticks = "```"
    while ticks in text:
        ticks += "`"
    return f"{ticks}{lang}\n{text.rstrip(chr(10))}\n{ticks}"


def render_case(code, iid, req, mut, pred, ex):
    feat, scen = req.get("feature") or {}, req.get("scenario") or {}
    L = [f"# {code}", "", f"- Mã ẩn danh: `{code}`", f"- instance_id: `{iid}`", "",
         "## Kịch bản", "",
         f"- Feature: {feat.get('title') or ''}",
         f"- Scenario: {scen.get('title') or ''}",
         f"- Tags: {' '.join(scen.get('tags') or [])}", ""]
    if feat.get("background"):
        L += ["Background của feature:", "", fence(feat["background"] if isinstance(feat["background"], str)
                                       else json.dumps(feat["background"], ensure_ascii=False, indent=1),
                                       "gherkin"), ""]
    L += [fence(scen.get("gherkin") or "", "gherkin"), "",
          "## Diff của mutant", "",
          f"- File: `{mut['file']}`, dòng {mut['start_line']}", "",
          fence(f"- {mut['original']}\n+ {mut['mutated']}", "diff"), "",
          "## Mã test", ""]
    for k, pf in enumerate(pred.get("produced_files") or [], 1):
        L += [f"### Tệp test {k}", "", fence(pf.get("code"), lang_of(iid)), ""]
    L += ["## Các bước (per_step)", "", "| # | Bước | Kết quả |", "|---|---|---|"]
    steps = ex.get("per_step") or [] if ex else []
    for k, s in enumerate(steps, 1):
        txt = (s.get("text") or "").replace("|", "\\|").replace("\n", " ")
        L.append(f"| {k} | {txt} | {s.get('result')} |")
    L.append("")
    for k, s in enumerate(steps, 1):
        if s.get("error"):
            L += [f"Lỗi ở bước {k}:", "", fence(scrub(s["error"])), ""]
    L += ["## stdout_tail", "", fence(scrub((ex or {}).get("stdout_tail"))), ""]
    return "\n".join(L)


def write_text(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def cmd_pack(args):
    seed, salt = read_secret(args.secret)
    if args.seed_hash:
        with open(args.seed_hash, encoding="ascii") as f:
            want = f.read().strip()
        if secret_hash(seed, salt) != want:
            raise PackError(f"seed:salt không khớp hash ở {args.seed_hash}")
    if inside_repo(args.key_out) and not args.publish_key:
        raise PackError("bảng giải mã phải ở ngoài repo trước khi nhãn được chốt (thêm --publish-key ở bước công bố)")
    if os.path.exists(args.out) and os.listdir(args.out):
        raise PackError(f"{args.out} đã có nội dung; xoá hoặc chọn thư mục khác")

    if args.all_instances:  # chạy thử: mọi instance có trong cả hai lượt, mutant giả
        ids = sorted(all_ids(args.treat, args.treat_prefix) & all_ids(args.ctrl, args.ctrl_prefix))
        if not args.fake_diff:
            raise PackError("--all-instances cần --fake-diff (mutants.json chỉ có 30 instance của E2)")
        mutants = {i: fake_mutant(i) for i in ids}
    else:
        rows = ea.load_sample()
        ids = sorted(r["instance_id"] for r in rows)
        with open(ea.MUTANTS, encoding="utf-8") as f:
            mutants = json.load(f)
        if args.fake_diff:
            mutants = {i: fake_mutant(i) for i in ids}
    mutant_of = {i: mutants[i]["id"] for i in ids}
    req = load_tasks(args.tasks or [BBUGGY])

    cases = []
    for luot, root, prefix in (("treat", args.treat, args.treat_prefix), ("ctrl", args.ctrl, args.ctrl_prefix)):
        R, _ = ea.load_run(root, prefix, set(ids), mutant_of)
        need = [i for i in ids if ea.needs_label(R[i])]
        ex, pr = load_exec(root, prefix, set(need)), load_preds(root, prefix, set(need))
        for i in need:
            if i not in ex:
                raise PackError(f"thiếu exec.jsonl cho ca trượt {luot} {i}")
            if i not in req:
                raise PackError(f"thiếu kịch bản cho {i}")
            cases.append({"instance_id": i, "luot": luot, "ex": ex[i], "pred": pr[i]})

    cases.sort(key=lambda c: (c["instance_id"], c["luot"]))
    r = int.from_bytes(hashlib.sha512(f"e2_pack-shuffle:{seed}:{salt}".encode()).digest(), "big")
    random.Random(r).shuffle(cases)
    width = max(3, len(str(len(cases))))
    for k, c in enumerate(cases, 1):
        c["code"] = f"{CODE_PREFIX}{k:0{width}d}"

    os.makedirs(args.out, exist_ok=True)
    for c in cases:
        write_text(os.path.join(args.out, c["code"] + ".md"),
                   render_case(c["code"], c["instance_id"], req[c["instance_id"]],
                               mutants[c["instance_id"]], c["pred"], c["ex"]))
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(LABEL_COLS)
    for c in sorted(cases, key=lambda c: c["code"]):
        w.writerow([c["code"]] + [""] * (len(LABEL_COLS) - 1))
    write_text(os.path.join(args.out, "e2_labels.csv"), buf.getvalue())

    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["ma_an", "luot", "instance_id"])
    for c in sorted(cases, key=lambda c: c["code"]):
        w.writerow([c["code"], c["luot"], c["instance_id"]])
    os.makedirs(os.path.dirname(os.path.abspath(args.key_out)), exist_ok=True)
    write_text(args.key_out, buf.getvalue())

    print(f"đã ghi {len(cases)} ca vào {args.out}; bảng giải mã ở {args.key_out}")
    print(f"e2_analysis.py sha256 (LF) = {file_hash(os.path.join(ROOT, 'work', 'WS2-hien', 'e2_analysis.py'))}")


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("selftest")
    g = sub.add_parser("gen-secret")
    g.add_argument("--out", required=True)
    g.add_argument("--backup", required=True)
    g = sub.add_parser("hash-secret")
    g.add_argument("file")
    g = sub.add_parser("hash-file")
    g.add_argument("file")
    g = sub.add_parser("scan")
    g.add_argument("dir")
    g.add_argument("--forbid", nargs="*")
    p = sub.add_parser("pack")
    p.add_argument("--treat", required=True)
    p.add_argument("--treat-prefix", required=True)
    p.add_argument("--ctrl", required=True)
    p.add_argument("--ctrl-prefix", required=True)
    p.add_argument("--secret", required=True, help="file một dòng <seed>:<salt>, ngoài repo")
    p.add_argument("--seed-hash", help="file hash đã push; có thì kiểm seed khớp")
    p.add_argument("--out", required=True)
    p.add_argument("--key-out", required=True)
    p.add_argument("--publish-key", action="store_true", help="cho ghi bảng giải mã vào repo (chỉ sau khi chốt nhãn)")
    p.add_argument("--tasks", nargs="*", help="file kịch bản (mặc định results/E2/inputs/Bbuggy.tasks.jsonl)")
    p.add_argument("--all-instances", action="store_true", help="chạy thử: mọi instance, không dùng sample.tsv")
    p.add_argument("--fake-diff", action="store_true", help="chạy thử: diff mutant giả")
    args = ap.parse_args()
    fn = {"selftest": cmd_selftest, "gen-secret": cmd_gen_secret, "hash-secret": cmd_hash_secret,
          "hash-file": cmd_hash_file, "scan": cmd_scan, "pack": cmd_pack}[args.cmd]
    try:
        return fn(args) or 0
    except (PackError, ea.ProtocolError) as e:
        print(f"DỪNG: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
