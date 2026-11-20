"""Nhánh B: view không che thân hàm.  Dựng view TH như benchmark (cùng repairs,
TARGET_CONTRACTS.md, omitted_paths, runtime pack), rồi chép lại từ base.tar.zst đúng
những file mà overlay TH đã thay (các file chứa thân hàm bị che).  Không sửa clone."""
import json, subprocess, tempfile, shutil
from pathlib import Path
from req2test import views

B_FACT = ("Implementation visibility: nothing is hidden; the complete implementation, "
          "including the target bodies and the helpers they delegate to, is visible.")
TH_PREFIX = "Implementation visibility:"
_orig_materialize = views.materialize


def overlay_files(project, instance_id):
    pd = views._project_dir(project, None)
    h = views.load_header(project, None)
    row = views.load_manifest_row(project, "th", instance_id, None)
    store = views._overlay_store(pd, h)
    ov = json.loads((store / "overlays" / f"{row['overlay']}.json").read_bytes())
    return [p for p, _ in ov["files"]], row


def restore_from_base(project, instance_id, out_dir):
    """Ghi đè các file overlay bằng bản base. Trả về danh sách file đã khôi phục."""
    paths, _ = overlay_files(project, instance_id)
    return extract_from_base(project, paths, out_dir)


def extract_from_base(project, paths, out_dir):
    """Chép các đường dẫn `paths` từ base.tar.zst vào out_dir. Trả về (có trong base, không có)."""
    base = views._project_dir(project, None) / "base.tar.zst"
    tmp = Path(tempfile.mkdtemp(prefix="r2tb-"))
    try:
        listing = subprocess.run(f"zstd -dc '{base}' | tar t", shell=True, check=True,
                                 capture_output=True, text=True).stdout.split("\n")
        in_base = [p for p in paths if p in set(listing)]
        if in_base:
            subprocess.run(["bash", "-c", f"zstd -dc '{base}' | tar x -C '{tmp}' -- \"$@\"", "_"]
                           + in_base, check=True)
        for p in in_base:
            dst = Path(out_dir) / p
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(tmp / p, dst)
        return in_base, [p for p in paths if p not in in_base]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def materialize_b(project, view, instance_id, out_dir, **kw):
    out = _orig_materialize(project, view, instance_id, out_dir, **kw)
    restore_from_base(project, instance_id, out_dir)
    return out


def b_task(row):
    """Bản sao task cho nhánh B: chỉ thay câu 'Implementation visibility'."""
    row = json.loads(json.dumps(row))
    facts = row["environment"]["facts"]
    hits = [i for i, f in enumerate(facts) if f.startswith(TH_PREFIX)]
    assert len(hits) == 1, f"{row['instance_id']}: {len(hits)} visibility facts"
    facts[hits[0]] = B_FACT
    return row


# ---- E2 (B-buggy): view B + đúng một mutant của benchmark, áp theo byte như engine mutate (apply mode)
E2_MUTANTS = Path.home() / "work/results/E2/inputs/mutants.json"


def apply_mutant(root, m):
    """Thay `original` bằng `mutated` tại (start_line, start_col), 1-based theo byte; kiểm tra byte gốc khớp."""
    f = Path(root) / m["file"]
    data = f.read_bytes()
    starts = [0] + [i + 1 for i, b in enumerate(data) if b == 0x0A]
    off = starts[m["start_line"] - 1] + m["start_col"] - 1
    orig = m["original"].encode()
    if data[off:off + len(orig)] != orig:
        raise RuntimeError(f"E2: {m['file']}:{m['start_line']}:{m['start_col']} không khớp byte gốc của mutant {m['id']}")
    f.write_bytes(data[:off] + m["mutated"].encode() + data[off + len(orig):])


def materialize_bbuggy(project, view, instance_id, out_dir, **kw):
    import os
    out = materialize_b(project, view, instance_id, out_dir, **kw)
    mutants = json.loads(Path(os.environ.get("E2_MUTANTS", E2_MUTANTS)).read_text())
    apply_mutant(out_dir, mutants[instance_id])
    return out
