#!/bin/bash
# planted toy controls for the C arms (nofilter mode, full toy ranges), same six toys as p13arms.py
cd /workspace/erdos470-grok-scratch/p13r14
for pr in "53 101" "59 1543" "97 151" "1009 103" "4999 151" "10007 227"; do
  set -- $pr
  ../venv/bin/python - $1 $2 <<'PY'
import sys, gmpy2
import p13arms as M
t0, r0 = int(sys.argv[1]), int(sys.argv[2]); r0 -= 1
while True:
    r0 = int(gmpy2.next_prime(r0))
    if gmpy2.is_prime(r0+6) and gmpy2.gcd(M.sig3(t0)*(r0+1)*(r0+7), t0**3*r0*(r0+6)) == 1: break
A, B = M.toy(t0, r0); E = M.Eq(A, B)
for arm in 'rt':
    with open(f"toy_{arm}.txt", 'w') as f: f.write(f"{A}\n{B}\n157\n{E.c}\n{E.y}\n{arm}\n1 1 1\n0\n0\n0\n")
open('toy.env', 'w').write(f"T0={t0} R0={r0} RLO={E.rlo} C={E.c} Y={E.y} U={E.u}\n")
PY
  source toy.env
  echo "toy t0=$T0 r0=$R0:"; ./p13arm toy_r.txt $RLO $((C-1)) nofilter; ./p13arm toy_t.txt $Y $U nofilter
done
