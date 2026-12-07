# AE-C2: an all-height sieve for a fixed value of N1 on the optional-631 branch.
# From Lemma S (x = 317^(e+1), y = 631^(f+1), G = x + y - 1, c = 2600351 sigma(T)):  c G = N1 x y - K2.
# Since 13 | c and T = (c - N1)/2612925 is an integer, every actual solution satisfies
#   (A) N1 x y = K2              (mod 13)
#   (B) N1 (x-1)(y-1) = K2       (mod 2612925 = 3^3 5^2 7^2 79)     [c = N1 mod 2612925, so c G = N1 G]
# together with the admissibility of (e, f). These depend on (e, f) only through periodic residues.
import sys
from math import gcd
from functools import reduce
K2 = 200027 * 3906945
MODS = [13, 27, 25, 49, 79]
def order(a, m):
    k, t = 1, a % m
    while t != 1: t = t * a % m; k += 1
    return k
lcm = lambda a, b: a * b // gcd(a, b)
Pe = reduce(lcm, [order(317, m) for m in MODS])
Pf = reduce(lcm, [order(631, m) for m in MODS])
P = lcm(lcm(Pe, 6), 2)          # admissibility of e is mod 6
Qf = lcm(Pf, 105 * 316)         # admissibility of f: gcd(f+1,105)=1, f != 315 mod 316
def classes(N1):
    good = []
    for e in range(P):
        if e % 2 or e % 3 == 2: continue
        x = pow(317, e + 1, 13 * 2612925)
        for f in range(Pf):
            y = pow(631, f + 1, 13 * 2612925)
            if (N1 * x * y - K2) % 13: continue
            if (N1 * (x - 1) * (y - 1) - K2) % 2612925: continue
            good.append((e, f))
    # keep only those (e mod P, f mod Pf) that also admit an admissible f in the class mod lcm(Pf, 105*316)
    out = []
    for e, f in good:
        if any(gcd(ff + 1, 105) == 1 and ff % 316 != 315 for ff in range(f if f else Pf, f + Qf, Pf)):
            out.append((e, f))
    return out
if __name__ == '__main__':
    print('periods: e mod', P, ' f mod', Pf)
    for N1 in map(int, sys.argv[1:]):
        g = classes(N1)
        print('N1 = %d: surviving (e mod %d, f mod %d) classes: %d' % (N1, P, Pf, len(g)), g[:12])
