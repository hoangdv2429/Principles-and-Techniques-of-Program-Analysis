#!/usr/bin/env python3
"""WS7 · Bảng vận hành v1.

Đọc log vận hành có sẵn trong results/<EXP>/ (timings.tsv, quota.tsv,
quota_events.tsv, llm_calls.tsv, gen_status.json, logs/batch.log, logs/eval.log)
và in ra các bảng của ops.md. Chỉ dùng thư viện chuẩn Python 3.

Chạy từ thư mục gốc repo:
    python work/WS7-duy/ops.py            # in bảng, ghi ops_table.csv, ops_masterba.csv,
                                          # cập nhật phần bảng giữa hai mốc trong ops.md
    python work/WS7-duy/ops.py --check    # chỉ kiểm tra ops.md có khớp số chạy ra không

Cách hiểu từng cột log và các quy ước tính: xem ops.md.
"""
import csv
import glob
import json
import re
import statistics
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "results"
OUT = Path(__file__).resolve().parent

# Thí nghiệm -> tài khoản ChatGPT Plus đã chạy (để gộp phiên cùng hạn mức).
# Máy chính (người điều phối): E1, E1r2, Aplus pilot. Thành viên zeki: Aplus2, Aplus2r2, E2.
EXPS = [
    ("E1", "main"),
    ("E1r2", "main"),
    ("Aplus", "main"),
    ("Aplus2", "zeki"),
    ("Aplus2r2", "zeki"),
    ("E2", "zeki"),
]
PROJECTS = ("algorand-sdk", "python-docx")
TZ = timezone(timedelta(hours=7))

BEGIN = "<!-- BEGIN ops.py -->"
END = "<!-- END ops.py -->"


# ---------- tiện ích ----------

def ts(s):
    """'2026-11-18T10:06:08+0700' hoặc '+07:00' hoặc '2026-11-20 11:03:47' (giờ VN)."""
    s = s.strip()
    for fmt in ("%Y-%m-%dT%H:%M:%S%z", "%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M"):
        try:
            d = datetime.strptime(s.replace("+07:00", "+0700"), fmt)
            return d if d.tzinfo else d.replace(tzinfo=TZ)
        except ValueError:
            pass
    raise ValueError(s)


def dur(s):
    """'H:MM:SS' hoặc '42s' -> giây."""
    s = s.strip()
    if s.endswith("s"):
        return int(s[:-1])
    h, m, sec = (int(x) for x in s.split(":"))
    return h * 3600 + m * 60 + sec


def session_start(fname):
    """rollout-2026-11-18T03-00-12-<uuid>.jsonl: giờ UTC lúc phiên Codex bắt đầu."""
    g = re.match(r"rollout-(\d{4}-\d\d-\d\dT\d\d-\d\d-\d\d)", fname)
    return datetime.strptime(g.group(1), "%Y-%m-%dT%H-%M-%S").replace(tzinfo=timezone.utc)


def num(x):
    return None if x in (None, "", "None", "null") else float(x)


def tsv(path):
    return list(csv.DictReader(open(path, encoding="utf-8"), delimiter="\t"))


def label_key(exp, label):
    """label -> (project, nhánh)."""
    proj = next((p for p in PROJECTS if p in label), None)
    m = re.search(r"-(A|B)-", label)
    br = m.group(1) if m and exp.startswith("E1") else ("A+" if exp.startswith("Aplus") else exp)
    return proj, br


def hms(sec):
    if sec is None:
        return "–"
    sec = int(round(sec))
    return f"{sec // 3600}:{sec % 3600 // 60:02d}:{sec % 60:02d}"


def union_len(intervals, lo, hi):
    """Tổng độ dài hợp các khoảng, cắt trong [lo, hi]."""
    iv = sorted((max(a, lo), min(b, hi)) for a, b in intervals)
    iv = [(a, b) for a, b in iv if b > a]
    tot, cur = 0.0, None
    for a, b in iv:
        if cur and a <= cur[1]:
            cur = (cur[0], max(cur[1], b))
        else:
            if cur:
                tot += (cur[1] - cur[0]).total_seconds()
            cur = (a, b)
    if cur:
        tot += (cur[1] - cur[0]).total_seconds()
    return tot


# ---------- đọc dữ liệu ----------

def waits(exp):
    """label -> [(bắt đầu chờ, hết chờ)] từ quota_events.tsv.
    Dòng 'throttle ... -> wait_until X' (chờ trước khi chạy tiếp) và dòng 'wait_until X'
    (chờ sau khi bị chặn hạn mức giữa chừng)."""
    p = RES / exp / "quota_events.tsv"
    w = defaultdict(list)
    if not p.exists():
        return w
    for r in tsv(p):
        g = re.search(r"wait_until (\d{4}-\d\d-\d\d \d\d:\d\d)", r["kind"])
        if g:
            w[r["label"]].append((ts(r["time"]), ts(g.group(1))))
    return w


def gen_steps(exp):
    """label -> (bắt đầu, kết thúc) của bước sinh test.
    E1/E1r2: timings.tsv (dòng gen-*, thời điểm ghi là lúc xong, cột 3 là thời lượng).
    A+: logs/batch.log có giờ bắt đầu từng project; giờ xong = cột time lớn nhất trong
    quota.tsv của label đó (gen.py ghi quota.tsv ngay sau mỗi vòng sinh).
    Aplus pilot không có giờ bắt đầu: lấy phiên Codex sớm nhất của label (ước lượng)."""
    steps = {}
    tp = RES / exp / "timings.tsv"
    if exp.startswith("E") and tp.exists():
        for row in csv.reader(open(tp), delimiter="\t"):
            if row[1].startswith("gen-"):
                end = ts(row[0])
                steps[f"{exp}-{row[1][4:]}"] = (end - timedelta(seconds=dur(row[2])), end)
        return steps, "timings.tsv"
    q = tsv(RES / exp / "quota.tsv")
    ends, first = {}, {}
    for r in q:
        ends[r["label"]] = max(ends.get(r["label"], ts(r["time"])), ts(r["time"]))
        st = session_start(r["session_file"])
        if r["instance_id"]:
            first[r["label"]] = min(first.get(r["label"], st), st)
    starts = {}
    bl = RES / exp / "logs" / "batch.log"
    if bl.exists():
        for line in open(bl, encoding="utf-8", errors="replace"):
            g = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) sinh test (\S+)", line)
            if g:
                lab = next((l for l in ends if l.endswith(g.group(2))), None)
                if lab:
                    starts[lab] = ts(g.group(1))
    src = "batch.log + quota.tsv" if starts else "ước lượng: phiên Codex đầu tiên → quota.tsv"
    for lab, e in ends.items():
        steps[lab] = (starts.get(lab, first.get(lab, e)), e)
    return steps, src


def eval_times(exp):
    """label/project -> giây chấm mutation.
    E1/E1r2: timings.tsv dòng eval-*. A+ mẫu vừa: logs/eval.log ('eval-<project> <n>s')."""
    out = {}
    if exp == "E2":
        return out  # AGENTS.md quy tắc 7: log chấm E2 đang khoá, không đọc
    tp = RES / exp / "timings.tsv"
    if exp.startswith("E") and tp.exists():
        for row in csv.reader(open(tp), delimiter="\t"):
            if row[1].startswith("eval-"):
                out[f"{exp}-{row[1][5:]}"] = dur(row[2])
    ep = RES / exp / "logs" / "eval.log"
    if ep.exists():
        for line in open(ep):
            g = re.match(r"\S+ eval-(\S+) (\d+)s", line.strip())
            if g:
                out[g.group(1)] = int(g.group(2))  # khoá theo project
    return out


def gen_status(exp):
    out = {}
    for f in glob.glob(str(RES / exp / "*.gen_status.json")):
        d = json.load(open(f))
        out[d["label"]] = d
    return out


def load_sessions():
    """Gộp quota.tsv của mọi thí nghiệm, khử trùng theo (tài khoản, session_file).
    gen.py ghi MỌI phiên Codex có mtime sau lúc bắt đầu vòng sinh, nên một phiên có thể
    xuất hiện ở nhiều dòng/nhiều label, và có phiên không thuộc instance nào (instance_id
    rỗng: lượt gọi công cụ BA dùng chung CODEX_HOME, hoặc phiên của lô chạy song song).
    Mỗi phiên giữ dòng ghi sau cùng (số token đầy đủ nhất) và instance_id nếu có."""
    sess = {}
    for exp, acct in EXPS:
        p = RES / exp / "quota.tsv"
        if not p.exists():
            continue
        for r in tsv(p):
            k = (acct, r["session_file"])
            t = ts(r["time"])
            cur = sess.get(k)
            iid = r["instance_id"] or (cur["iid"] if cur else "")
            lab = r["label"] if r["instance_id"] or not cur else cur["label"]
            e = exp if r["instance_id"] or not cur else cur["exp"]
            if cur is None or t >= cur["t"] or (num(r["total_tokens"]) or 0) > (cur["tokens"] or 0):
                cur = dict(acct=acct, exp=e, label=lab, iid=iid, t=t,
                           start=session_start(r["session_file"]),
                           tokens=num(r["total_tokens"]), calls=int(r["calls_est"] or 0),
                           p5=num(r["primary_5h_used_pct"]), wk=num(r["secondary_week_used_pct"]),
                           r5=num(r["primary_resets_at"]), rwk=num(r["secondary_resets_at"]))
            cur.update(iid=iid, label=lab, exp=e)
            sess[k] = cur
    return list(sess.values())


def quota_deltas(sessions):
    """Phần trăm hạn mức là số CỘNG DỒN trong một khung (5 giờ hoặc tuần), không phải mức
    tiêu thụ của phiên. Cách lấy chênh lệch: với mỗi tài khoản và mỗi khung (xác định bằng
    resets_at, làm tròn phút), xếp các mẫu theo (thời điểm ghi, giờ bắt đầu phiên); phần
    tăng của giá trị lớn nhất đã thấy được tính cho label của mẫu làm nó tăng.
    Mốc của mẫu đầu tiên trong khung: 0 nếu khung bắt đầu (resets_at − độ dài khung) không
    sớm hơn phiên đó quá 10 phút, tức khung do chính lô này mở; ngược lại khung đã có
    phần dùng từ trước (ngoài log) nên lấy chính mẫu đầu làm mốc (Δ của phiên đầu = 0,
    hơi thiếu). Trả về {label: [Δ5h, Δtuần]}."""
    d = defaultdict(lambda: [0.0, 0.0])
    for idx, (pk, rk, length) in enumerate((("p5", "r5", 5 * 3600), ("wk", "rwk", 7 * 86400))):
        best = {}
        for s in sorted(sessions, key=lambda s: (s["t"], s["start"])):
            if s[pk] is None or s[rk] is None:
                continue  # phiên bị chặn hạn mức: rate_limits rỗng
            w = (s["acct"], round(s[rk] / 60))
            if w not in best:
                opened = s[rk] - length
                best[w] = 0.0 if s["start"].timestamp() - opened <= 600 else s[pk]
            prev = best[w]
            if s[pk] > prev:
                d[s["label"]][idx] += s[pk] - prev
                best[w] = s[pk]
    return d


# ---------- dựng bảng ----------

def build():
    sessions = load_sessions()
    qd = quota_deltas(sessions)
    rows = []
    notes = []
    for exp, acct in EXPS:
        if not (RES / exp / "quota.tsv").exists():
            continue
        steps, gsrc = gen_steps(exp)
        w = waits(exp)
        ev = eval_times(exp)
        gs = gen_status(exp)
        groups = defaultdict(list)
        for lab in set(steps) | set(gs):
            groups[label_key(exp, lab)].append(lab)
        for (proj, br), labs in sorted(groups.items()):
            n = sum(gs[l]["predicted"] for l in labs if l in gs)
            n_task = sum(gs[l]["n"] for l in labs if l in gs)
            wall = sum((steps[l][1] - steps[l][0]).total_seconds() for l in labs if l in steps)
            wait = sum(union_len(w.get(l, []), *steps[l]) for l in labs if l in steps)
            if exp.startswith("E1"):
                evs = [ev[l] for l in labs if l in ev]
            else:
                evs = [ev[proj]] if proj in ev else []
            # token, lượt gọi: chỉ phiên gắn được instance thuộc các label này
            per_inst = defaultdict(lambda: [0.0, 0])
            blocked = 0
            for s in sessions:
                if s["exp"] == exp and s["label"] in labs and s["iid"]:
                    if s["tokens"] is None:
                        blocked += 1
                        continue
                    per_inst[s["iid"]][0] += s["tokens"]
                    per_inst[s["iid"]][1] += s["calls"]
            unmapped = sum(1 for s in sessions if s["exp"] == exp and s["label"] in labs and not s["iid"])
            toks = [v[0] for v in per_inst.values()]
            calls = [v[1] for v in per_inst.values()]
            d5 = sum(qd[l][0] for l in labs)
            dw = sum(qd[l][1] for l in labs)
            rows.append(dict(
                exp=exp, account=acct, project=proj, branch=br, chunks=len(labs),
                n_tasks=n_task, n_predicted=n,
                gen_wall_s=round(wall), gen_wait_s=round(wait), gen_net_s=round(wall - wait),
                gen_net_per10_s=round((wall - wait) / n * 10) if n else None,
                gen_time_source=gsrc,
                eval_s=sum(evs) if evs else None,
                eval_per10_s=round(sum(evs) / n * 10) if evs and n else None,
                inst_with_tokens=len(toks),
                tokens_mean=round(statistics.mean(toks)) if toks else None,
                tokens_median=round(statistics.median(toks)) if toks else None,
                calls_mean=round(statistics.mean(calls), 2) if calls else None,
                sessions_blocked=blocked, sessions_unmapped=unmapped,
                d5h_pct=round(d5, 1), dweek_pct=round(dw, 1),
                d5h_per10=round(d5 / n * 10, 1) if n else None,
                dweek_per10=round(dw / n * 10, 1) if n else None,
            ))
    return rows, sessions, qd


def masterba():
    out = []
    for exp in ("Aplus", "Aplus2"):
        p = RES / exp / "llm_calls.tsv"
        if not p.exists():
            continue
        calls = tsv(p)
        stage_secs = {}
        tp = RES / exp / "timings.tsv"
        for row in csv.reader(open(tp), delimiter="\t"):
            stage_secs[(row[1], row[2])] = dur(row[3])  # trùng (feature, bước): giữ dòng sau
        feats = defaultdict(lambda: dict(calls=0, err=0, secs=0, tin=0, tout=0, stages=set()))
        for c in calls:
            f, stage = c["label"].split("/")
            x = feats[f]
            x["calls"] += 1
            x["err"] += c["status"] != "ok"
            x["secs"] += int(c["secs"])
            x["tin"] += int(c["in_tokens"])
            x["tout"] += int(c["out_tokens"])
            x["stages"].add(stage)
        for f, x in sorted(feats.items()):
            st = [stage_secs.get((f, s)) for s in ("brd", "srs", "basic", "detail")]
            wall = sum(v for v in st if v is not None)
            out.append(dict(exp=exp, feature=f, calls=x["calls"], errors=x["err"],
                            call_secs=x["secs"], wall_secs=wall,
                            wall_missing=",".join(s for s, v in zip(("brd", "srs", "basic", "detail"), st) if v is None),
                            in_tokens=x["tin"], out_tokens=x["tout"]))
    return out


# ---------- in markdown ----------

def md_table(head, rows):
    s = "| " + " | ".join(head) + " |\n|" + "|".join("---" for _ in head) + "|\n"
    for r in rows:
        s += "| " + " | ".join("–" if v is None else str(v) for v in r) + " |\n"
    return s


def fmt_int(x):
    return "–" if x is None else f"{int(x):,}".replace(",", ".")


def render(rows, mb, sessions):
    o = []
    o.append("### Bảng 1. Thời gian sinh test và chấm mutation\n")
    o.append(md_table(
        ["Thí nghiệm", "Project", "Nhánh", "Instance (dự đoán/task)", "Sinh: tổng", "Sinh: chờ hạn mức",
         "Sinh: thực", "Sinh thực /10 inst", "Chấm", "Chấm /10 inst"],
        [[r["exp"], r["project"], r["branch"], f'{r["n_predicted"]}/{r["n_tasks"]}', hms(r["gen_wall_s"]),
          hms(r["gen_wait_s"]), hms(r["gen_net_s"]), hms(r["gen_net_per10_s"]),
          hms(r["eval_s"]), hms(r["eval_per10_s"])] for r in rows]))
    srcs = sorted({(r["exp"], r["gen_time_source"]) for r in rows})
    o.append("\nNguồn thời gian sinh: " + "; ".join(f"{e}: {s}" for e, s in srcs) + ".\n")

    o.append("\n### Bảng 2. Token và lượt gọi model mỗi instance (sinh test)\n")
    o.append(md_table(
        ["Thí nghiệm", "Project", "Nhánh", "Instance có số token", "Token TB", "Token trung vị",
         "Lượt gọi TB", "Phiên bị chặn hạn mức"],
        [[r["exp"], r["project"], r["branch"], f'{r["inst_with_tokens"]}/{r["n_predicted"]}',
          fmt_int(r["tokens_mean"]), fmt_int(r["tokens_median"]), r["calls_mean"], r["sessions_blocked"]]
         for r in rows]))
    um = defaultdict(lambda: [0, 0.0])
    for s in sessions:
        if not s["iid"]:
            um[s["exp"]][0] += 1
            um[s["exp"]][1] += s["tokens"] or 0
    o.append("\nPhiên Codex không gắn được instance (không tính vào Bảng 2, vẫn tính vào Bảng 3): "
             + "; ".join(f"{e}: {n} phiên, {fmt_int(t)} token" for e, (n, t) in sorted(um.items())) + ".\n")

    o.append("\n### Bảng 3. Hạn mức ChatGPT Plus tiêu thụ (điểm phần trăm)\n")
    o.append(md_table(
        ["Thí nghiệm", "Tài khoản", "Project", "Nhánh", "Instance", "Δ khung 5 giờ", "Δ khung tuần",
         "Khung 5 giờ /10 inst", "Khung tuần /10 inst"],
        [[r["exp"], r["account"], r["project"], r["branch"], r["n_predicted"], r["d5h_pct"], r["dweek_pct"],
          r["d5h_per10"], r["dweek_per10"]] for r in rows]))
    tot = defaultdict(lambda: [0, 0.0, 0.0])
    for r in rows:
        k = (r["exp"], r["account"])
        tot[k][0] += r["n_predicted"]
        tot[k][1] += r["d5h_pct"]
        tot[k][2] += r["dweek_pct"]
    o.append("\nGộp theo thí nghiệm:\n\n")
    o.append(md_table(
        ["Thí nghiệm", "Tài khoản", "Instance", "Δ khung 5 giờ", "Δ khung tuần", "5 giờ /10 inst", "Tuần /10 inst"],
        [[e, a, n, round(p, 1), round(w, 1), round(p / n * 10, 1), round(w / n * 10, 1)]
         for (e, a), (n, p, w) in tot.items()]))

    o.append("\n### Bảng 4. Công cụ BA tạo sinh, theo feature\n")
    o.append(md_table(
        ["Thí nghiệm", "Feature", "Lượt gọi", "Lượt lỗi", "Thời gian 4 bước", "Tổng giây trong lượt gọi",
         "Token vào", "Token ra"],
        [[m["exp"], m["feature"], m["calls"], m["errors"],
          hms(m["wall_secs"]) + (f' (thiếu {m["wall_missing"]})' if m["wall_missing"] else ""),
          hms(m["call_secs"]), fmt_int(m["in_tokens"]), fmt_int(m["out_tokens"])] for m in mb]))
    agg = defaultdict(list)
    for m in mb:
        agg[m["exp"]].append(m)
    o.append("\nTóm tắt mỗi feature:\n\n")
    summ = []
    for e, ms in agg.items():
        c = [m["calls"] for m in ms]
        summ.append([e, len(ms), sum(c), f"{min(c)}–{max(c)} (TB {statistics.mean(c):.1f})",
                     sum(m["errors"] for m in ms),
                     f'{hms(min(m["call_secs"] for m in ms))}–{hms(max(m["call_secs"] for m in ms))}',
                     fmt_int(statistics.mean(m["in_tokens"] for m in ms)),
                     fmt_int(statistics.mean(m["out_tokens"] for m in ms))])
    o.append(md_table(["Thí nghiệm", "Feature", "Tổng lượt gọi", "Lượt gọi/feature", "Lượt lỗi",
                       "Giây trong lượt gọi/feature", "Token vào TB/feature", "Token ra TB/feature"], summ))
    return "".join(o)


def main():
    rows, sessions, _ = build()
    mb = masterba()
    body = render(rows, mb, sessions)
    md = OUT / "ops.md"
    block = f"{BEGIN}\n{body}{END}"
    text = md.read_text(encoding="utf-8") if md.exists() else f"{BEGIN}\n{END}\n"
    new = re.sub(re.escape(BEGIN) + r".*?" + re.escape(END), lambda _: block, text, flags=re.S)
    if "--check" in sys.argv:
        ok = new == text
        print("ops.md khớp số chạy ra" if ok else "ops.md KHÔNG khớp; chạy lại ops.py không có --check")
        sys.exit(0 if ok else 1)
    with open(OUT / "ops_table.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0]))
        wr.writeheader()
        wr.writerows(rows)
    with open(OUT / "ops_masterba.csv", "w", newline="", encoding="utf-8") as f:
        wr = csv.DictWriter(f, fieldnames=list(mb[0]))
        wr.writeheader()
        wr.writerows(mb)
    md.write_text(new, encoding="utf-8")
    print(body)


if __name__ == "__main__":
    main()
