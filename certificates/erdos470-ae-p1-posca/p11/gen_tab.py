"""Per-prime height boxes for the 631-free census: finite heights 1..4 with output coprime to 3*5*7*317, then the tail
[first permitted e>=5, infinity) with index range [I(p^e), p/(p-1)).  Logs to 25 digits (mpmath, 40-digit working precision)."""
from math import isqrt, gcd
import mpmath
mpmath.mp.dps = 40
F = 3*5*7*317
P = [n for n in range(943, 6200) if all(n % d for d in range(2, isqrt(n)+1))]
sig = lambda p, e: (p**(e+1)-1)//(p-1)
with open('tab.txt', 'w') as f:
    f.write(f"{len(P)}\n")
    for p in P:
        opts = []
        for e in range(1, 5):
            if gcd(sig(p, e), F) == 1:
                v = mpmath.log(mpmath.mpf(sig(p, e))/mpmath.mpf(p)**e); opts.append((e, v, v))
        e = 5
        while gcd(sig(p, e), F) != 1: e += 1
        v = mpmath.log(mpmath.mpf(sig(p, e))/mpmath.mpf(p)**e); opts.append((-e, v, mpmath.log(mpmath.mpf(p)/(p-1))))
        f.write(f"{p} {len(opts)} " + " ".join(f"{e} {mpmath.nstr(lo, 25)} {mpmath.nstr(hi, 25)}" for e, lo, hi in opts) + "\n")
B = 104*((317**5-1)//316); C = 105*317**4
print("log T =", mpmath.nstr(mpmath.log(mpmath.mpf(C)/B), 30))
