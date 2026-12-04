"""Slice version of def6_ext3 for large h0: primes w in [W0, W1)."""
import sys, time
from math import gcd, isqrt
from sympy import factorint, divisors, isprime, divisor_sigma, primerange
h0, W0, W1 = (int(v) for v in sys.argv[1:4]); a = int(divisor_sigma(h0)); assert a == 2 * h0 - 6
W0 = max(W0, a // 6 + 1); W1 = min(W1, a // 2 + 3); n = found = 0; t = time.time()
for w in primerange(W0, W1):
    if h0 % w == 0: continue
    S = a * (w + 1); dl = 6 * w - a; N = S * S + dl * (S + 6); n += 1
    if dl * w - S >= isqrt(N) + 1: continue
    for d1 in divisors(N):
        if d1 * d1 > N: break
        d2 = N // d1
        if (d1 + S) % dl or (d2 + S) % dl: continue
        u, v = (d1 + S) // dl, (d2 + S) // dl
        if w < u < v and isprime(u) and isprime(v) and gcd(u * v, h0) == 1:
            h = h0 * w * u * v; assert int(divisor_sigma(h)) == 2 * h - 6
            found += 1; print(f"FOUND h={h} = {h0}*{w}*{u}*{v}", flush=True)
print(f"END h0={h0} w in [{W0},{W1}) primes_w={n} found={found} secs={time.time()-t:.0f}", flush=True)
