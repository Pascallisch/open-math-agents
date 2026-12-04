"""Executable challenge to 'every witness uses the central gap'. For every weird N <= NMAX (all are even here),
let E = sigma(N) - 2N and m = product of the prime powers of N with prime <= E (Team Existence's canonical core).
Weird  <=>  E is not a subset sum of the divisors of m that are <= E. Classify where E sits relative to s = sigma(m) - m:
  lower: E < s   central: s < E < m   middle: m < E < sigma(m)   kernel: E > sigma(m)
Control: the weird list must start 70, 836, 4030, 5830, 7192, 7912, 9272, 10430 (OEIS A006037)."""
import sys
from collections import Counter
from sympy import factorint, divisors
NMAX = int(sys.argv[1])
sig = [0] * (NMAX + 1)
for d in range(1, NMAX + 1):
    for k in range(d, NMAX + 1, d): sig[k] += d
weird, cls = [], Counter(); examples = {}
for N in range(2, NMAX + 1):
    E = sig[N] - 2 * N
    if E <= 0: continue
    ds = [d for d in divisors(N) if d <= E and d < N]
    mask, full = 1, (1 << (E + 1)) - 1
    for d in ds:
        mask |= (mask << d) & full
        if mask >> E & 1: break
    if mask >> E & 1: continue
    weird.append(N)
    f = factorint(N); m = 1
    for p, e in f.items():
        if p <= E: m *= p ** e
    S = sum(divisors(m)); s = S - m
    t = 'lower' if E < s else 'central' if E < m else 'middle' if E < S else 'kernel'
    cls[t] += 1; examples.setdefault(t, []).append((N, E, m)) if len(examples.get(t, [])) < 5 else None
assert weird[:8] == [70, 836, 4030, 5830, 7192, 7912, 9272, 10430], weird[:8]
print(f"NMAX={NMAX} weird={len(weird)} odd_weird={sum(n % 2 for n in weird)} classes={dict(cls)}")
for t, ex in examples.items(): print(t, "examples (N, E, m):", ex)
