"""Gọi tools/overnight/gen.py nguyên vẹn (model, effort, cờ Codex, chờ hạn mức, cách ly lượt bị chặn),
chỉ trỏ driver sang drive_ym.py trong thư mục này. Không sửa tools/. Như y-kien-1-2/gen_yk.py.
Dùng: python3 gen_ym.py --branch {E2o|E2p} --tasks T --out O --label L --logdir D [--workers N --max-resets K]
"""
import importlib.util
import os
import sys
from pathlib import Path

GEN = Path.home() / "work/tools/overnight/gen.py"
spec = importlib.util.spec_from_file_location("gen", GEN)
gen = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gen)
gen.HERE = Path(__file__).resolve().parent  # gen.py chỉ dùng HERE để tìm drive.py
if not (gen.HERE / "drive.py").exists():
    os.symlink("drive_ym.py", gen.HERE / "drive.py")
sys.exit(gen.main())
