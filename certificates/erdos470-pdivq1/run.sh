#!/bin/sh
# Usage: sh run.sh build|search|summary|validate      (T=threads, default 3; PY=python, default python3)
set -e
T=${T:-3}; PY=${PY:-python3}
cd "$(dirname "$0")"
case "$1" in
build)
  gcc -O2 -fopenmp -Wall -o sqfree_weird_search sqfree_weird_search.c -lm ;;
search)
  for k in 5 6 7; do ./sqfree_weird_search $k 10000000 --threads $T --out runs/odd_k$k.txt; done
  ./sqfree_weird_search 8 600000000 --threads $T --out runs/odd_k8.txt
  grep FLAGGED runs/odd_k8.txt | sort -u > runs/odd_k8_flagged_prefixes.txt
  ./sqfree_weird_search 8 600000000 --threads $T --only runs/odd_k8_flagged_prefixes.txt \
      --fallback-bits 8589934592 --out runs/odd_k8_flagged_rerun.txt ;;
summary)
  for f in runs/odd_k*.txt; do
    awk -v f=$f '/^DONE/{n++; for(i=1;i<=NF;i++){split($i,kv,"="); s[kv[1]]+=kv[2]}}
      END{printf "%s prefixes=%d cores=%d E_in_gap=%d prime_q=%d rescued=%d weird=%d flagged=%d\n",f,n,s["cores"],s["ucand"],s["primeq"],s["rescued"],s["weird"],s["flagged"]}' $f
  done
  grep -h '^WEIRD' runs/odd_k*.txt || echo "no WEIRD lines" ;;
validate)
  for k in 3 4 5 6; do ./sqfree_weird_search $k 10000000 --even --threads $T --bitlim 64 --verify 100000000 | grep WEIRD || true; done
  ./sqfree_weird_search 7 10000000 --threads 1 --bitlim 64 --verify 268435456 | grep -c DONE
  $PY brute_force_check.py 5000000
  for k in 3 4 5; do $PY independent_check.py $k --even; done
  for k in 5 6; do $PY independent_check.py $k; done ;;
*) echo "usage: sh run.sh build|search|summary|validate"; exit 1 ;;
esac
