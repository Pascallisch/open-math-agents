#!/usr/bin/env python3
"""Checks for the n = 3m seed lemma (Erdős 470(i), gcd(n, sigma(n)) = 3).

1. Seed facts: for the seeds 105 and 1155, the subset sums A of the proper divisors cover
   [L, T - L] and every gap between consecutive elements of A is at most g.
2. Worked examples: the family conditions hold and an explicit divisor subset sums to the excess.
3. Sanity sweep: every odd squarefree primitive abundant n = 3m <= BOUND with gcd(n, sigma(n)) = 3
   whose primes are below PMAX is enumerated, classified, and checked to be semiperfect.
Usage: python3 -I check_gcd3.py [BOUND] [PMAX]   (defaults 1e10 and 3000)
"""
import sys
from math import gcd, prod

def primes_below(x):
    s = bytearray([1]) * x; s[0:2] = b"\0\0"
    for i in range(2, int(x ** 0.5) + 1):
        if s[i]: s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(x) if s[i]]

def divisors(ps):
    d = [1]
    for p in ps: d += [x * p for x in d]
    return sorted(d)

def sigma(ps): return prod(p + 1 for p in ps)

def seed_data(ps):
    P = prod(ps); D = [d for d in divisors(ps) if d < P]; T = sum(D)
    reach = 1
    for d in D: reach |= reach << d
    bits = bin(reach)[2:][::-1]
    pos = [i for i in range(T + 1) if bits[i] == "1"]
    miss = [i for i in range(T + 1) if bits[i] == "0"]
    L = max(i for i in miss if i <= T // 2) + 1 if miss else 0
    assert all(bits[i] == "1" for i in range(L, T - L + 1))
    g = max(b - a for a, b in zip(pos, pos[1:]))
    return P, T, L, g, reach

SEEDS = {105: (3, 5, 7), 1155: (3, 5, 7, 11)}

def in_family(full, seedP):
    """full: sorted primes of n. True if n = seedP * r meets the lemma's hypotheses."""
    seed = SEEDS[seedP]
    if tuple(full[:len(seed)]) != seed: return False
    P, T, L, g, _ = seed_data(seed)
    r = full[len(seed):]
    for p in r:
        if p * g > T - 2 * L + 1: return False
        T *= p + 1
    return sigma(r) < 2 * prod(r)          # r deficient

def subset_sum(target, D):
    D = sorted(D, reverse=True); suf = [0] * (len(D) + 1)
    for i in range(len(D) - 1, -1, -1): suf[i] = suf[i + 1] + D[i]
    def go(i, t):
        if t == 0: return []
        if i == len(D) or suf[i] < t: return None
        if D[i] <= t:
            r = go(i + 1, t - D[i])
            if r is not None: return [D[i]] + r
        return go(i + 1, t)
    return go(0, target)

def main():
    bound = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10 ** 10
    pmax = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
    sys.setrecursionlimit(100000)
    print("seed P T L g  (A(proper divisors of P) contains [L, T-L]; gaps of A at most g)")
    for P, ps in SEEDS.items():
        print("seed", *seed_data(ps)[:4])
    for full in [(3, 5, 7, 11, 17), (3, 5, 7, 11, 521, 523)]:
        n = prod(full); s = sigma(full); E = s - 2 * n
        D = [d for d in divisors(full) if d < n]; sub = subset_sum(E, D)
        assert sub and sum(sub) == E and len(set(sub)) == len(sub) and all(n % d == 0 and d < n for d in sub)
        print("example n", n, "=", "*".join(map(str, full)), "gcd(n,sigma)", gcd(n, s), "E", E,
              "family105", in_family(full, 105), "family1155", in_family(full, 1155))
        print("  E =", " + ".join(map(str, sub)))
    # sanity sweep
    P5 = primes_below(pmax)[2:]               # primes >= 5
    cands = []
    def dfs(i, m, s, ps):
        for j in range(i, len(P5)):
            p = P5[j]
            if 3 * m * p > bound: break
            if any((p + 1) % q == 0 for q in ps): continue   # keeps gcd(m, sigma(m)) = 1
            m2, s2, ps2 = m * p, s * (p + 1), ps + [p]
            if 4 * s2 > 6 * m2:                                  # n = 3*m2 abundant
                n, sg = 3 * m2, 4 * s2
                if s2 % 3 == 0 and 2 * m2 > s2 and all(sg * q < 2 * n * (q + 1) for q in ps2):
                    cands.append([3] + ps2)                      # primitive: all n/q deficient
            else:
                dfs(j + 1, m2, s2, ps2)
    dfs(0, 1, 1, [])
    fam105 = fam1155 = either = semi = 0
    for full in cands:
        n = prod(full); s = sigma(full); E = s - 2 * n
        assert gcd(n, s) == 3 and E > 0 and E % 6 == 0
        a, b = in_family(full, 105), in_family(full, 1155)
        fam105 += a; fam1155 += b; either += a or b
        sub = subset_sum(E, [d for d in divisors(full) if d < n])
        assert sub is not None and sum(sub) == E
        semi += 1
    print(f"sweep n <= {bound:.0e}, primes < {pmax}: candidates {len(cands)}, family105 {fam105}, "
          f"family1155 {fam1155}, in either {either}, semiperfect {semi}")

if __name__ == "__main__":
    main()
