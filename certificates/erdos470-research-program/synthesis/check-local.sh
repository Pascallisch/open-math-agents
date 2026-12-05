#!/usr/bin/env bash
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
mathlib=${MATHLIB_ROOT:-/workspace/work/erdos470/reviews/rejoin-formal/mathlib}
export PATH="${LEAN_BIN:-/workspace/work/interval-lean/lean-4.33.1-linux/bin}:$PATH"
cd "$mathlib"
deps=$(lake env printenv LEAN_PATH)
cd "$src"
export LEAN_PATH="$src:$deps"
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT
lean --version
for file in "$@"; do
  lean -DwarningAsError=true -o "$out/${file%.lean}.olean" "$file"
  echo "compiled $file"
done
