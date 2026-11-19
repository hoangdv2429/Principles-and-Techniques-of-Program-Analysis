"""Chạy req2test.inference.run_agent không sửa clone.  --branch B thay views.materialize
bằng viewb.materialize_b.  python3 drive.py {A|B} <run_agent args...>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
branch = sys.argv.pop(1)
from req2test import views
from req2test.inference import run_agent
if branch == "B":
    import viewb
    views.materialize = viewb.materialize_b
    run_agent.views.materialize = viewb.materialize_b
elif branch not in ("A", "Aplus"):  # Aplus: view TH như A; đặc tả UT đã nằm trong task (aplus_tasks.py)
    sys.exit("branch must be A, Aplus or B")
sys.argv[0] = "run_agent"
sys.exit(run_agent.main())
