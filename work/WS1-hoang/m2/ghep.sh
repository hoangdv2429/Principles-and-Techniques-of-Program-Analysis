#!/usr/bin/env bash
# Ghép slide M2 của cả nhóm thành một file PDF, theo thứ tự trình bày.
# Dùng (từ gốc repo hoặc bất kỳ đâu): bash work/WS1-hoang/m2/ghep.sh
# - Dựng lại slide của Hoàng (make_data.py + tectonic) nếu có tectonic; không thì dùng PDF đã commit.
# - Slide của các bạn: dùng work/WS<n>-<tên>/m2/slides.pdf đã commit trên nhánh đang checkout.
# - Thiếu file nào thì báo THIẾU và bỏ qua, vẫn ghép phần còn lại.
# - Mỗi mục là "đường/dẫn.pdf" (cả file) hoặc "đường/dẫn.pdf:TRANG" với TRANG dạng 1, 2-3 hoặc 2- (đến hết).
# Đầu ra: work/WS1-hoang/m2/build/M2.pdf (không commit, xem .gitignore).
set -euo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"
OUT="$HERE/build/M2.pdf"
TECTONIC="${TECTONIC:-$(command -v tectonic || true)}"
[ -z "$TECTONIC" ] && [ -x "$HOME/r2t-work/tectonic/tectonic" ] && TECTONIC="$HOME/r2t-work/tectonic/tectonic"

# Thứ tự trình bày (đề xuất trong nguon_so.md; Hoàng chốt). Sửa danh sách này để đổi thứ tự.
ORDER=(
  "work/WS1-hoang/m2/mo_dau.pdf"
  "work/WS2-hien/m2/slides.pdf:1"        # Hiền: trang 1, related work
  "work/WS7-duy/m2/slides.pdf"
  "work/WS3-thuyanh/m2/slides.pdf"
  "work/WS6-viet/m2/slides.pdf"
  "work/WS2-hien/m2/slides.pdf:2-"       # Hiền: từ trang 2, kết quả E2
  "work/WS5-luu/m2/slides.pdf"
  "work/WS4-hao/m2/slides.pdf"
  "work/WS1-hoang/m2/ket_luan.pdf"
)

if [ -n "$TECTONIC" ]; then
  echo "Dựng lại slide của Hoàng bằng $TECTONIC"
  (cd "$HERE" && python3 -B make_data.py >/dev/null \
     && "$TECTONIC" -c minimal mo_dau.tex && "$TECTONIC" -c minimal ket_luan.tex)
else
  echo "Không có tectonic: dùng mo_dau.pdf, ket_luan.pdf đã commit (có thể cũ)."
fi

mkdir -p "$HERE/build"
rm -f "$HERE"/build/phan-*.pdf
files=()
k=0
for item in "${ORDER[@]}"; do
  f="${item%%:*}"; pages=""; [ "$item" != "$f" ] && pages="${item#*:}"
  if [ ! -f "$ROOT/$f" ]; then
    printf '  THIẾU %s\n' "$item"; continue
  fi
  if [ -z "$pages" ]; then
    files+=("$ROOT/$f"); printf '  có    %s\n' "$item"; continue
  fi
  first="${pages%%-*}"; last="${pages#*-}"; [ "$pages" = "$first" ] && last="$first"
  k=$((k + 1)); part="$HERE/build/phan-$k.pdf"
  args=(-dFirstPage="$first"); [ -n "$last" ] && args+=(-dLastPage="$last")
  gs -q -dBATCH -dNOPAUSE -dSAFER -sDEVICE=pdfwrite "${args[@]}" -sOutputFile="$part" "$ROOT/$f"
  files+=("$part"); printf '  có    %s\n' "$item"
done

[ ${#files[@]} -gt 0 ] || { echo "Không có file nào để ghép."; exit 1; }
gs -q -dBATCH -dNOPAUSE -dSAFER -sDEVICE=pdfwrite -dAutoRotatePages=/None \
   -sOutputFile="$OUT" "${files[@]}"
echo "Đã ghép ${#files[@]}/${#ORDER[@]} phần: ${OUT#$ROOT/}"
