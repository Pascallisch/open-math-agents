#!/bin/bash
set -euo pipefail
mkdir -p ae-t22-direct-trap-int-shards
python - <<'PY' >ae-t22-quartic-direct-trap-scopes.txt
N=541700044235;step=10_000_000_000
for l in range(0,N,step):print(l,min(N-1,l+step-1))
PY
xargs -P "${JOBS:-2}" -n 2 bash -c 'set -e; f="ae-t22-direct-trap-int-shards/$1-$2.out"; [[ -f "$f" ]] && exit 0; ./ae-t22-quartic-direct-int-124 trap "$1" "$2" <ae-t22-quartic-direct-plan.txt >"$f.tmp" && mv "$f.tmp" "$f"' _ <ae-t22-quartic-direct-trap-scopes.txt
