"""Dựng task nhánh A+ = task A + đặc tả unit test (UT) do master-ba sinh từ file feature.

python3 aplus_tasks.py A_TASKS.jsonl OUT.jsonl FEATURE=MB_PROJECT_DIR:HEADER_LINES ...

- FEATURE: đường dẫn feature như trong instance_id (vd. python-docx/features/tbl-cell-access.feature).
- MB_PROJECT_DIR: projects/PRJ-### của master-ba đã chạy xong stage detail.
- HEADER_LINES: số dòng intake đứng trước dòng 1 của file feature (intake = vài dòng giới thiệu + ```gherkin).

Chọn ca UT cho từng instance theo truy vết của master-ba: TC-UT -> mục detail -> basic -> SRS -> REQ,
REQ mang source_ref = khoảng dòng của intake. Ca UT được giữ nếu một REQ của nó chạm khoảng dòng của
scenario đang xét. Không ca nào khớp -> đưa toàn bộ đặc tả UT của feature (ghi lại trong meta).
Chỉ thêm MỘT fact vào environment.facts; phần còn lại của task giữ nguyên như nhánh A.
"""
import collections, glob, json, re, sys
from pathlib import Path

FACT_HEAD = ("Unit-test specification for this feature, written by a requirements-analysis "
             "pipeline (master-ba) from the feature file alone, without access to the code. "
             "It describes what the requirement implies should be checked; names, inputs and "
             "expected values are its own reading of the requirement, not facts about the code.")


def load_ut(prj: Path):
    docs = sorted(glob.glob(str(prj / "json" / "*" / "DOC-TEST_UT-*.json")))
    if not docs:
        raise SystemExit(f"{prj}: no DOC-TEST_UT document (detail stage not done?)")
    doc = json.load(open(docs[-1]))
    content = doc.get("content", doc)
    return docs[-1], content["items"]


def req_ranges(prj: Path):
    out = {}
    for f in (prj / "requirements").glob("REQ-*.json"):
        r = json.load(open(f))
        m = re.search(r"#L(\d+)(?:-L(\d+))?$", r.get("source_ref") or "")
        if m:
            out[r["id"]] = (int(m.group(1)), int(m.group(2) or m.group(1)))
    return out


def upstream_reqs(prj: Path):
    links = json.load(open(prj / "traceability" / "links.json"))
    up = collections.defaultdict(set)
    for l in links:
        up[l["to_id"]].add(l["from_id"])

    def reqs(node):
        seen, todo, out = set(), [node], set()
        while todo:
            n = todo.pop()
            for p in up.get(n, ()):  # đi ngược lên thượng nguồn
                base = p.split("#")[0] if p.startswith("REQ-") else p
                if p in seen:
                    continue
                seen.add(p)
                if base.startswith("REQ-"):
                    out.add(base)
                todo.append(p)
        return out
    return reqs


def scenario_spans(feature_text: str):
    lines = feature_text.splitlines()
    starts = [i + 1 for i, l in enumerate(lines) if re.match(r"\s*Scenario( Outline)?:", l)]
    return {s: (s, (starts[k + 1] - 1) if k + 1 < len(starts) else len(lines))
            for k, s in enumerate(starts)}


def render(items):
    out = []
    for it in items:
        steps = "; ".join(it.get("steps") or [])
        out.append(f"- {it['test_id']}: precondition: {it.get('precondition', '')} | input: "
                   f"{it.get('input', '')} | steps: {steps} | expected: {it.get('expected', '')}")
    return "\n".join(out)


def main():
    src, dst, specs = sys.argv[1], sys.argv[2], sys.argv[3:]
    feats = {}
    for s in specs:
        feat, rest = s.split("=", 1)
        prj, hdr = rest.rsplit(":", 1)
        prj = Path(prj)
        doc, items = load_ut(prj)
        reqs_of = upstream_reqs(prj)
        intake = next((prj / "intake").glob("*")).read_text()
        body = intake.split("```gherkin\n", 1)[1].rsplit("```", 1)[0]
        feats[feat] = dict(doc=doc, items=items, reqs_of=reqs_of, ranges=req_ranges(prj),
                           hdr=int(hdr), spans=scenario_spans(body))
    meta, n = [], 0
    with open(dst, "w") as out:
        for line in open(src):
            row = json.loads(line)
            feat, ln = row["instance_id"].rsplit(":", 1)
            if feat not in feats:
                continue
            F = feats[feat]
            lo, hi = F["spans"][int(ln)]
            lo, hi = lo + F["hdr"], hi + F["hdr"]  # sang số dòng của intake
            keep = []
            for it in F["items"]:
                rs = F["reqs_of"](it["test_id"]) | F["reqs_of"](f"{Path(F['doc']).name.split('.')[0]}#{it.get('item_id', '')}")
                if any(F["ranges"].get(r, (0, -1))[0] <= hi and F["ranges"].get(r, (0, -1))[1] >= lo for r in rs):
                    keep.append(it)
            fallback = not keep
            chosen = F["items"] if fallback else keep
            row["environment"]["facts"] = row["environment"]["facts"] + [FACT_HEAD + "\n\n" + render(chosen)]
            out.write(json.dumps(row, ensure_ascii=False) + "\n")
            meta.append(dict(instance_id=row["instance_id"], ut_doc=F["doc"], n_ut_total=len(F["items"]),
                             n_ut_given=len(chosen), fallback_all=fallback))
            n += 1
    json.dump(meta, open(dst + ".meta.json", "w"), indent=1)
    print(f"{n} A+ task(s) -> {dst}")
    for m in meta:
        print(f"  {m['instance_id']}: {m['n_ut_given']}/{m['n_ut_total']} UT{' (all, no trace match)' if m['fallback_all'] else ''}")


if __name__ == "__main__":
    main()
