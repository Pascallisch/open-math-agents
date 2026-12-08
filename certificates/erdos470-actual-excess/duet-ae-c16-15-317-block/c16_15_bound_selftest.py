"""Self-test of the exact sigma(R)/R bracket used by c16_15_317_block.py: for random R built from primes > 942 (and 631),
with smooth and rough parts mixed, check  aS * (1 + 1/(C+1-1))... precisely  low <= sigma(R)/R <= up  with the same code."""
import random
from math import gcd, log, prod
from fractions import Fraction
from sympy import primerange, randprime, factorint
def sig(f): return prod((q**(a+1) - 1)//(q - 1) for q, a in f.items())
B = 200000; PB = prod(primerange(943, B))*631
rng = random.Random(5); bad = 0; n = 0
small = list(primerange(943, B)) + [631]
for t in range(3000):
    f = {}
    for _ in range(rng.randrange(0, 9)):
        q = rng.choice(small); f[q] = f.get(q, 0) + rng.choice([1, 1, 1, 2, 3])
    for _ in range(rng.randrange(0, 4)):
        q = randprime(B, rng.choice([10**6, 10**9, 10**15])); f[q] = f.get(q, 0) + rng.choice([1, 1, 2])
    if not f: continue
    R = prod(q**a for q, a in f.items()); n += 1
    g = gcd(PB % R, R); C = R
    while True:
        d = gcd(C, g)
        if d == 1: break
        C //= d
    S = R//C; fS = factorint(S) if S > 1 else {}
    aS = Fraction(sig(fS), S); k = 0 if C == 1 else int(log(C)/log(B)) + 1
    up = aS*Fraction(B, B - 1)**k; low = aS*(Fraction(C + 1, C) if C > 1 else 1)
    A = Fraction(sig(f), R)
    if not (low <= A <= up): bad += 1; print("BAD", f)
print("bracket self-test: %d random R, violations %d" % (n, bad))
