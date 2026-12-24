"""Sàng bằng luật từ khoá (bước 2a của ke_hoach.md): bỏ bài đã trích, loại bản ghi và lĩnh vực ngoài phạm vi.

Dùng: python3 loc.py <tệp tạm .json của tim.py> <tệp tạm ra .json>. Ghi loc_dem.json.
"""
import json, re, sys
from collections import Counter
from pathlib import Path

from tim import chuan

O = Path(__file__).resolve().parent
BIB = O.parents[2] / "Reference/references.bib"
LOAI_BAN_GHI = {"dataset", "dissertation", "peer-review", "editorial", "erratum", "paratext", "libguides", "supplementary-materials", "software"}
NGOAI = re.compile(
    r"\b(gui|mobile|android|ios app|verilog|rtl|hardware|vhdl|systemverilog|fpga|robot\w*|autonomous (driving|vehicle\w*)|automotive"
    r"|quantum|smart contracts?|solidity|student\w*|education\w*|classroom|teaching|course|medical|clinical|penetration|jailbreak\w*|red.?teaming"
    r"|game|games|web ui|circuit\w*|compiler fuzzing|deep learning librar\w+)\b", re.I)


def main():
    ds = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    bib = {chuan(re.sub(r"[{}\\]", "", t)) for t in re.findall(r"^\s*title\s*=\s*\{(.+)\},?\s*$", BIB.read_text(encoding="utf-8"), re.M)}
    dem, giu, trich = Counter(), [], []
    for r in ds:
        k = chuan(r["ten"])
        if k in bib:
            dem["đã trích"] += 1
            trich.append(r["ten"])
        elif r["loai"] in LOAI_BAN_GHI:
            dem["loại bản ghi"] += 1
        elif NGOAI.search(r["ten"]):
            dem["lĩnh vực ngoài phạm vi (theo tên bài)"] += 1
        else:
            giu.append(r)
    Path(sys.argv[2]).write_text(json.dumps(giu, ensure_ascii=False), encoding="utf-8")
    (O / "loc_dem.json").write_text(json.dumps(dict(vao=len(ds), bo=dem, con_lai=len(giu), da_trich_tim_lai_duoc=sorted(trich)),
                                               ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(len(ds), dict(dem), len(giu))


if __name__ == "__main__":
    main()
