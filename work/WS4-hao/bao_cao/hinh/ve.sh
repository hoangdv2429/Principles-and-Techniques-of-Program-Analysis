#!/usr/bin/env bash
# Vẽ lại Hình 1.2 (TO-BE): to_be.tikz -> to_be.pdf, to_be.png (300 dpi, cho slide và bản Word).
# Cần: xelatex, gói TikZ, font TeX Gyre Heros, pdftoppm. Chạy từ bất kỳ đâu.
set -euo pipefail
cd "$(dirname "$0")"
T=$(mktemp -d)
cp to_be.tex to_be.tikz "$T"/
(cd "$T" && xelatex -interaction=nonstopmode -halt-on-error to_be.tex >/dev/null)
cp "$T"/to_be.pdf .
pdftoppm -r 300 -png -singlefile to_be.pdf to_be
rm -rf "$T"
echo "đã ghi to_be.pdf, to_be.png"
