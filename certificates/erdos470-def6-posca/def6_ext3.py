"""Three-prime extensions h = h0 w u v (w < u < v primes coprime to h0) with sigma(h) = 2h - 6.
Prefix g = h0 w: S = sigma(g) = a (w+1), delta = 2g - S = 6w - a (needs > 0, i.e. w > a/6), then
   (delta u - S)(delta v - S) = S^2 + delta (S + 6)       (two-prime identity at deficiency 6).
u > w needs delta w - S < sqrt(N), giving w < a/2 + 1 roughly; we scan all primes w in (a/6, a/2 + 2] exactly.
  python3 def6_ext3.py h0"""
import sys
from math import gcd, isqrt
from sympy import factorint, divisors, isprime, divisor_sigma, primerange
h0 = int(sys.argv[1]); a = int(divisor_sigma(h0)); assert a == 2 * h0 - 6
found = 0; nw = 0
for w in primerange(a // 6 + 1, a // 2 + 3):
    if h0 % w == 0: continue
    S = a * (w + 1); dl = 6 * w - a
    if dl <= 0: continue
    N = S * S + dl * (S + 6); nw += 1
    if dl * w - S >= isqrt(N) + 1: continue
    for d1 in divisors(N):
        if d1 * d1 > N: break
        d2 = N // d1
        if (d1 + S) % dl or (d2 + S) % dl: continue
        u, v = (d1 + S) // dl, (d2 + S) // dl
        if w < u < v and isprime(u) and isprime(v) and gcd(u * v, h0) == 1:
            h = h0 * w * u * v; assert int(divisor_sigma(h)) == 2 * h - 6
            found += 1; print(f"FOUND h={h} = {h0}*{w}*{u}*{v}  sigma(h) = 2h-6 verified", flush=True)
print(f"END h0={h0} w-range=({a//6}, {a//2+2}] primes_w={nw} found={found}")
