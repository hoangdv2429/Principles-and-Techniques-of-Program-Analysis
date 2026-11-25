"""Chạy req2test.inference.run_agent cho ý kiến 1 và 2, không sửa tools/ hay bản clone Req2Test-Bench.

Giống tools/overnight/drive.py (thay views.materialize lúc chạy), thêm ba nhánh:
  E2p      view B + mutant E2 (như Bbuggy), prompt "kịch bản là chuẩn" (prompt_e2p.diff)
  E2pctrl  view B, code đúng (như B của E2ctrl), cùng prompt "kịch bản là chuẩn"
  Bnorun   view B, prompt gốc; gói behave trong rootfs của runtime python-docx bị làm rỗng
           (tmpfs chỉ đọc) trong sandbox sinh test, nên agent không chạy được test.
           Môi trường chấm (req2test evaluate) không dùng file này, không bị ảnh hưởng.
Dùng: python3 drive_yk.py {E2p|E2pctrl|Bnorun} <run_agent args...>   (gen_yk.py gọi file này)
"""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/work/tools/overnight"))
branch = sys.argv.pop(1)
from req2test import views  # noqa: E402
from req2test.inference import run_agent  # noqa: E402
import viewb  # noqa: E402

# ---- Prompt "kịch bản là chuẩn" (ý kiến 1). Chép nguyên văn từ kế hoạch mục 3.1; đổi cả hai câu "run and pass".
OLD1 = "that makes ONE scenario run and pass against the unmodified production code."
NEW1 = ("that makes ONE scenario run against the unmodified production code and checks exactly what the "
        "scenario requires. The Gherkin scenario is the specification and the oracle. The production code "
        "may contain bugs. If the code's behaviour contradicts the scenario, keep the assertion the scenario "
        "requires; do not change inputs, expected values or steps to make the test pass.")
OLD2 = "that makes exactly that scenario run and pass against the unmodified production code."
NEW2 = ("that makes exactly that scenario run against the unmodified production code and checks exactly "
        "what the scenario requires.")


def prompt_e2p(build):
    def wrapped(row):
        p = build(row)
        for old, new in ((OLD1, NEW1), (OLD2, NEW2)):
            if p.count(old) != 1:
                raise SystemExit(f"prompt_e2p: câu gốc xuất hiện {p.count(old)} lần, cần đúng 1: {old!r}")
            p = p.replace(old, new)
        return p
    return wrapped


# ---- Chặn chạy test (ý kiến 2)
BEHAVE_REL = "usr/local/lib/python3.12/site-packages/behave"


def sandbox_norun(orig):
    def wrapped(setup, args, command, net, start, hide):
        extra = []
        for b in setup["binds"]:
            for rel in (BEHAVE_REL, "rootfs/" + BEHAVE_REL):  # pack python-docx: rt/rootfs/usr/... tại /r2t-rt
                if os.path.isdir(os.path.join(b["source"], rel)):
                    extra.append(os.path.join(b["target"], rel))
        if not extra:
            raise SystemExit("Bnorun: không tìm thấy gói behave trong các bind của sandbox; dừng, không sinh. "
                             f"binds={[(b['source'], b['target']) for b in setup['binds']]}")
        print(f"Bnorun: làm rỗng {extra}", file=sys.stderr, flush=True)
        if os.environ.get("YK_DRY"):  # chỉ kiểm, không gọi agent
            raise SystemExit(f"YK_DRY: hide={list(hide) + extra}")
        return orig(setup, args, command, net, start, list(hide) + extra)
    return wrapped


if branch == "E2p":
    mat = viewb.materialize_bbuggy
elif branch in ("E2pctrl", "Bnorun"):
    mat = viewb.materialize_b
else:
    sys.exit("branch must be E2p, E2pctrl or Bnorun")
views.materialize = mat
run_agent.views.materialize = mat
if branch in ("E2p", "E2pctrl"):
    run_agent.build_prompt = prompt_e2p(run_agent.build_prompt)
if branch == "Bnorun":
    run_agent.sandbox = sandbox_norun(run_agent.sandbox)
sys.argv[0] = "run_agent"
sys.exit(run_agent.main())
