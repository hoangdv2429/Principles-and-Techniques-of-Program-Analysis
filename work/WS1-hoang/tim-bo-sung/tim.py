"""Chạy 5 truy vấn của ke_hoach.md trên OpenAlex.

Ghi so_dem.json (số đếm) và ban_ghi.csv (siêu dữ liệu, không kèm tóm tắt).
Tóm tắt chỉ lưu vào tệp tạm theo tham số để sàng, không đưa vào repo.
Dùng: python3 tim.py <tệp tạm .json>
"""
import csv, json, re, sys, time, unicodedata, urllib.parse, urllib.request
from datetime import date
from pathlib import Path

O = Path(__file__).resolve().parent
LLM = '("large language model" OR "large language models" OR LLM OR LLMs OR "coding agent" OR "coding agents")'
TEST = ('("test generation" OR "test case generation" OR "unit test" OR "unit tests" OR "test suite" OR "test suites"'
        ' OR "acceptance test" OR "acceptance tests" OR "test oracle" OR "test oracles")')
Q = {
    "Q1": f'{LLM} AND {TEST} AND ("natural language requirements" OR "software requirements" OR "user stories" OR "user story" OR Gherkin OR BDD OR "behavior-driven" OR "acceptance criteria" OR "requirements specification" OR "from specifications")',
    "Q2": f'{LLM} AND {TEST} AND ("mutation testing" OR "mutation score" OR "mutation analysis" OR mutants)',
    "Q3": f'{LLM} AND {TEST} AND ("buggy code" OR "incorrect code" OR "faulty code" OR "code under test" OR "actual behavior" OR "expected behavior" OR "intended behavior")',
    "Q4": f'{LLM} AND {TEST} AND ("execution feedback" OR "mutation feedback" OR "feedback loop" OR "iterative repair" OR "quality gate" OR "quality gates" OR "test validation")',
    "Q5": f'{LLM} AND ("test specification" OR "test specifications" OR "test scenarios" OR "test plan" OR "test design" OR "manual test cases") AND ("test generation" OR "test case generation" OR "test automation" OR "test scripts")',
}
TOI_DA = 1000


def chuan(t):
    t = unicodedata.normalize("NFKD", t or "").lower()
    return re.sub(r"[^a-z0-9]+", " ", t).strip()


def goi(q, trang):
    u = "https://api.openalex.org/works?" + urllib.parse.urlencode({
        "filter": f"title_and_abstract.search:{q},publication_year:2023-2026",
        "per-page": 200, "page": trang, "sort": "relevance_score:desc",
        "select": "id,doi,title,publication_year,type,primary_location,authorships,abstract_inverted_index"})
    with urllib.request.urlopen(u, timeout=60) as r:
        return json.load(r)


def main():
    dem, gop = {}, {}
    for ma, q in Q.items():
        lay, trang, tong = 0, 1, None
        while True:
            d = goi(q, trang)
            tong = d["meta"]["count"]
            for w in d["results"]:
                k = chuan(w["title"])
                if not k:
                    continue
                inv = w.get("abstract_inverted_index") or {}
                tt = " ".join(t for _, t in sorted((p, t) for t, ps in inv.items() for p in ps))
                loc = w.get("primary_location") or {}
                r = gop.setdefault(k, dict(id=w["id"].rsplit("/", 1)[1], nam=w["publication_year"], loai=w["type"],
                                           ten=w["title"], doi=w["doi"] or "",
                                           noi=((loc.get("source") or {}).get("display_name") or ""),
                                           tac_gia="; ".join(a["author"]["display_name"] for a in w["authorships"][:3]),
                                           q=set(), tom_tat=""))
                r["q"].add(ma)
                if len(tt) > len(r["tom_tat"]):
                    r["tom_tat"] = tt
            lay += len(d["results"])
            if not d["results"] or lay >= min(tong, TOI_DA):
                break
            trang += 1
            time.sleep(0.3)
        dem[ma] = dict(tong=tong, da_lay=lay, chuoi=q)
        print(ma, tong, lay)
    ds = sorted(gop.values(), key=lambda r: (r["ten"].lower(), r["id"]))
    for r in ds:
        r["q"] = " ".join(sorted(r["q"]))
    Path(sys.argv[1]).write_text(json.dumps(ds, ensure_ascii=False), encoding="utf-8")
    with open(O / "ban_ghi.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["id", "nam", "loai", "ten", "tac_gia", "noi_dang", "doi", "truy_van", "co_tom_tat"])
        for r in ds:
            w.writerow([r["id"], r["nam"], r["loai"], r["ten"], r["tac_gia"], r["noi"], r["doi"], r["q"], int(bool(r["tom_tat"]))])
    (O / "so_dem.json").write_text(json.dumps(dict(ngay=str(date.today()), truy_van=dem,
        tong_tho=sum(d["da_lay"] for d in dem.values()), sau_bo_trung=len(ds),
        thieu_tom_tat=sum(not r["tom_tat"] for r in ds)), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("tho", sum(d["da_lay"] for d in dem.values()), "duy nhat", len(ds))


if __name__ == "__main__":
    main()
