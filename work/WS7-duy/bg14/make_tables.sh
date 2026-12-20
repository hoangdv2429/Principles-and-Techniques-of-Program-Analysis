#!/usr/bin/env bash
# BG-14 · make_tables.sh (nháp của Duy, 15/12/2026)
# Một lệnh dựng lại mọi bảng số của báo cáo từ dữ liệu trong repo. Không gọi model, không chạy benchmark,
# không chấm mutation, không dùng mạng. Chỉ cần Python 3 (riêng ch5_1_so_lieu.py cần scipy).
#
# Chạy từ gốc repo, trên một bản checkout sạch:
#     bash make_tables.sh
# Script chạy từng bước, rồi in `git status`: file kết quả nào bị đổi nghĩa là số không còn tái lập như đã ghi.
# Bước có `--check` thì tự so với file đã commit và không ghi gì.
set -u
cd "$(git rev-parse --show-toplevel)"
PY=${PYTHON:-python3}
export PYTHONHASHSEED=0 PYTHONDONTWRITEBYTECODE=1
ok=0; fail=0; failed=()
step() {  # step "<nhãn>" <thư mục chạy> <lệnh...>
  local label=$1 dir=$2; shift 2
  local t0=$SECONDS
  if (cd "$dir" && "$@" >/dev/null 2>"${TMPDIR:-/tmp}/make_tables.err"); then
    ok=$((ok+1)); printf '  ok    %-44s %4ss\n' "$label" $((SECONDS-t0))
  else
    fail=$((fail+1)); failed+=("$label"); printf '  LỖI   %-44s %4ss  %s\n' "$label" $((SECONDS-t0)) "$(tail -1 "${TMPDIR:-/tmp}/make_tables.err")"
  fi
}
R=$PWD

echo "RQ1, RQ2: E1 (A so với B)"
# tools/e1/analyze.py đọc ~/.req2test/runs (ngoài repo) nên không đưa vào; số E1 tính lại từ
# results/E1*/runs/*/*/th/instances.jsonl ở bước "đóng góp C1–C4 (Duy) --check" bên dưới.
step "ch5.1 RQ1 (Hiền, cần scipy)"              "$R" $PY work/WS2-hien/ch5_1_so_lieu.py
step "nguyên nhân trượt (Hiền)"                 "$R" $PY work/WS2-hien/fail_causes.py
step "A+ tính lại (Hiền)"                       "$R" $PY work/WS2-hien/aplus_recompute.py
step "E2 precision (Hiền)"                      "$R" $PY work/WS2-hien/e2_precision.py
step "ch5.2 RQ2 (Việt)"                         "$R" $PY work/WS6-viet/bao_cao/so_lieu.py
step "y1-mo-rong M1 (Hoàng)"                    "$R/work/WS1-hoang/y1-mo-rong" $PY tinh.py
step "y1-mo-rong M2 (Hoàng)"                    "$R/work/WS1-hoang/y1-mo-rong" $PY tinh_m2.py

echo "RQ3: Pass so với KC, cổng trên dữ liệu cũ"
step "context.table (Hoàng)"                    "$R" $PY work/WS1-hoang/quan_sat/context_table.py
step "sửa context.table (Hoàng)"                "$R" $PY work/WS1-hoang/quan_sat/sua_context_table.py tinh
step "cổng 1 (Hoàng)"                           "$R" $PY work/WS1-hoang/quan_sat/cong1.py
step "cổng 2 algorand (Hoàng)"                  "$R" $PY work/WS1-hoang/quan_sat/cong2_algorand.py
step "cổng 4 (Hoàng)"                          "$R" $PY work/WS1-hoang/quan_sat/cong4.py
step "y1-mo-rong sau cổng 2 (Hoàng)"            "$R" $PY work/WS1-hoang/quan_sat/y1mr_sau_cong2.py
step "RQ3 P(KC|pass), AUC (Duy)"                "$R" $PY -I work/WS7-duy/bao_cao/rq3_so.py

echo "RQ4: A+, đặc tả UT, BG-09, DevBench"
step "đồng thuận mã hoá UT (Thuỳ Anh)"          "$R" $PY work/WS3-thuyanh/agreement.py
step "UT so với A+ (Thuỳ Anh)"                  "$R" $PY work/WS3-thuyanh/ut_vs_aplus.py
step "A+ so với mức dao động (Duy) --check"     "$R" $PY -I work/WS7-duy/aplus_vs_noise.py --check
step "BG-09 kết quả cuối (Việt)"                "$R/work/WS6-viet/xac_nhan" $PY analyze_final.py
step "BG-09 kiểm chứng (Duy)"                   "$R" $PY -I work/WS7-duy/bg09/kiem_chung.py
step "DevBench (Hào)"                           "$R" $PY work/WS4-hao/bao_cao/so_lieu.py
step "JUnit của Hào, đo chính thức (Lưu)"       "$R/work/WS5-luu/junit_hao" $PY so_sanh.py

echo "Chung: độ ổn định, vận hành, đóng góp, EXPERIMENTS"
step "độ ổn định E1 (Duy) --check"              "$R" $PY -I work/WS7-duy/stability.py --check
step "vận hành (Duy) --check"                   "$R" $PY -I work/WS7-duy/ops.py --check
step "BG-18 hạn mức A+ (Duy)"                   "$R" $PY -I work/WS7-duy/bg18_quota.py
step "đóng góp C1–C4 (Duy) --check"             "$R" $PY -I work/WS7-duy/dong_gop_so.py --check
step "EXPERIMENTS.md (Duy)"                     "$R" $PY -I work/WS7-duy/check_experiments.py

echo
echo "Xong: $ok bước đạt, $fail bước lỗi."
if [ "$fail" -gt 0 ]; then
  for f in "${failed[@]}"; do
    echo "  lỗi: $f"
  done
fi
echo "File đã commit bị đổi sau khi chạy (rỗng = mọi bảng tái lập đúng):"
# Chỉ đổi kiểu xuống dòng (fail_causes.csv ghi CRLF) thì không tính là đổi số.
changed=$(git diff --ignore-cr-at-eol --numstat | cut -f3)
echo "${changed:-  (rỗng)}"
[ "$fail" -eq 0 ] && [ -z "$changed" ]
