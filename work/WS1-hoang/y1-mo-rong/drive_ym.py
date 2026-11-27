"""Chạy req2test.inference.run_agent cho nghiên cứu ý kiến 1 mở rộng, không sửa tools/ hay bản clone.

Hai nhánh, cùng view B + một mutant cài sẵn (viewb.materialize_bbuggy; mutant lấy từ file trong biến môi
trường E2_MUTANTS, do chay.sh đặt là mutants_1.json hoặc mutants_2.json):
  E2o  prompt gốc của task B (như E2 cũ, nhánh Bbuggy của tools/overnight/drive.py)
  E2p  prompt "kịch bản là chuẩn": đổi đúng hai câu như y-kien-1-2/drive_yk.py (prompt_e2p.diff)
Dùng: python3 drive_ym.py {E2o|E2p} <run_agent args...>   (gen_ym.py gọi file này)
"""
import os
import sys

sys.path.insert(0, os.path.expanduser("~/work/tools/overnight"))
branch = sys.argv.pop(1)
from req2test import views  # noqa: E402
from req2test.inference import run_agent  # noqa: E402
import viewb  # noqa: E402

# Chép nguyên văn từ work/WS1-hoang/y-kien-1-2/drive_yk.py (kiem_prompt.py so hai bản trước khi chạy).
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


if branch not in ("E2o", "E2p"):
    sys.exit("branch must be E2o or E2p")
if not os.environ.get("E2_MUTANTS"):
    sys.exit("thiếu E2_MUTANTS (chay.sh đặt mutants_1.json hoặc mutants_2.json); dừng, không sinh")
views.materialize = viewb.materialize_bbuggy
run_agent.views.materialize = viewb.materialize_bbuggy
if branch == "E2p":
    run_agent.build_prompt = prompt_e2p(run_agent.build_prompt)
sys.argv[0] = "run_agent"
sys.exit(run_agent.main())
