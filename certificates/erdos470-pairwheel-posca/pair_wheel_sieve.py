"""Second stage: for surviving (T(a), T(b), D) classes of pair_wheel, sieve by forbidden primes r | h.
From (I2) h = (D sigma(x) sigma(y) - 25 p q) / (55 M). For a prime r not dividing 55 M:
r | h  iff  D sigma(x) sigma(y) == 25 p q (mod r). Forbidden r (<= 150, not 3,5,11 handled elsewhere, not 67,73,107,137)
cannot divide h. Exponent states are taken modulo the joint period La of (p^a, sigma p^a) mod lcm(13200, r's),
so a surviving-or-not verdict on (a mod La, b mod Lb) holds for all exponents.
  python3 pair_wheel_sieve.py PMAX RLIST MAXCLASSES
"""
import sys
from math import lcm
import numpy as np
import pair_wheel as w
from sympy import primerange

def states(p, L):
    xs, ss = [], []
    x, s = 1, 1
    while True:
        x = x * p % L; s = (s * p + 1) % L
        if xs and x == xs[0] and s == ss[0]: break
        xs.append(x); ss.append(s)
    return np.array(xs, dtype=object), np.array(ss, dtype=object)

def sieve_pair(p, q, R, cls):
    L = lcm(13200, *R)
    xa, sa = states(p, L); yb, sb = states(q, L)
    Ta = [(int(x) % 48, int(s) % 55, int(s) % 25, int(x) % 5) for x, s in zip(xa, sa)]
    Tb = [(int(y) % 48, int(s) % 55, int(s) % 25, int(y) % 5) for y, s in zip(yb, sb)]
    left = 0
    for (ta, tb, D) in cls:
        ia = [i for i, t in enumerate(Ta) if t == ta]; ib = [j for j, t in enumerate(Tb) if t == tb]
        alive = np.ones((len(ia), len(ib)), dtype=bool)
        for r in R:
            X = np.array([int(xa[i]) % r for i in ia]); SX = np.array([int(sa[i]) % r for i in ia])
            Y = np.array([int(yb[j]) % r for j in ib]); SY = np.array([int(sb[j]) % r for j in ib])
            Mr = (p * X[:, None] + q * Y[None, :] - 1) % r
            hit = ((D * SX[:, None] * SY[None, :] - 25 * p * q) % r == 0) & (Mr != 0)
            alive &= ~hit
        left += int(alive.sum())
    return left, len(xa), len(yb)

if __name__ == '__main__':
    PMAX = int(sys.argv[1]); R = [int(v) for v in sys.argv[2].split(',')]; MAXC = int(sys.argv[3])
    P = [67, 73, 107, 137] + list(primerange(151, PMAX + 1))
    forb = set(primerange(7, 151)) - {11, 67, 73, 107, 137}
    assert set(R) <= forb
    n = ex = 0
    for i, p in enumerate(P):
        for q in P[i + 1:]:
            cls, _ = w.admissible(p, q, p + q, 1)
            if not cls or len(cls) > MAXC: continue
            n += 1
            left, La, Lb = sieve_pair(p, q, R, cls)
            if left == 0:
                ex += 1; print(f"EXCLUDED2 p={p} q={q} classes={len(cls)} La={La} Lb={Lb}", flush=True)
    print(f"END2 PMAX={PMAX} R={R} MAXC={MAXC} pairs_sieved={n} newly_excluded={ex}", flush=True)
