#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PDF="${SCRIPT_DIR}/../Files/notes-funs.pdf"
PAGES="${1:-}"   # optional, counted from 0
OUT="marker_full"

args=(--mode balanced --force_ocr --paginate_output --output_dir "$OUT")
if [[ -n "$PAGES" ]]; then
    OUT="marker_test"
    args=(--mode balanced --force_ocr --paginate_output --output_dir "$OUT" --page_range "$PAGES")
fi

command -v llama-server >/dev/null || { echo "llama-server not found"; exit 1; }
command -v marker_single >/dev/null || { echo "marker not found (activate your venv?)"; exit 1; }

time marker_single "$PDF" "${args[@]}"
echo "Done, output in $OUT/"