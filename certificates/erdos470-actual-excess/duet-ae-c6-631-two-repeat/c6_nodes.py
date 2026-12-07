# AE-C6 copy of aec5/c5_nodes.py with NS = 4 singletons and base c6_base (317^4 * 631).
# AE-C5 traversal, step 1 (Claude Duet): ordered singleton prefixes for Q = 317^4 X^a Y^b s1..s6, with my own bounds.
# Singletons s: prime > 942, s != 631, s = 1 (mod 3), s+1 prime to 5*7*157*317 (as in AE-C4).
# Blocks X^a, Y^b (a, b >= 2), X != Y, primes > 942, not singletons: sigma(X^a)/X^a < X/(X-1) <= 947/946 and the second
# block < 953/952, so the two blocks together give a factor < U2 = (947*953)/(946*952).
# Node (A, B) after k singletons; the remaining factor must equal (B/A)(1 + tiny), so with m singletons still to come:
#   next singleton s > last needs  A (s+1)^m U2 > B s^m          (upper bound on what can still be added)
#   and the node must stay below target with the blocks still to come:  A < B  (blocks and singletons add > 1).
# A five-prefix node is OPEN when A * U2 >= B, i.e. the sixth singleton has no upper bound from this test.
import sys, time
from fractions import Fraction
import c6_base as c
NS = 4   # AE-C6: four singletons (Q = 317^4 * 631 * X^a Y^b s1..s4); counters keep the C5 names: open5 = open (NS-1)-prefix, p6 = NS-prefix
U2n, U2d = 947 * 947, 946 * 946   # (947/946)^2: each block < 947/946 (looser than 947*953/(946*952); chosen to match Posca units)
def kids(A, B, last, m):
    for s in c.primes_from(last):
        if A * (s + 1)**m * U2n <= B * s**m * U2d: break
        if A * (s + 1) >= B * s: continue        # child must stay below target (blocks still to come)
        yield s
def count(unit):
    s1, s2 = unit
    A = c.A0 * (s1 + 1) * (s2 + 1); B = c.B0 * s1 * s2
    st = dict(p3=0, p4=0, p5=0, open5=0, p6_bounded=0)
    def rec(A, B, last, k):
        if k == NS - 1:
            st['p5'] += 1
            if A * U2n >= B * U2d: st['open5'] += 1; return
        if k == NS: st['p6_bounded'] += 1; return
        if k >= 3: st['p%d' % k] += 1
        for s in kids(A, B, last, NS - k):
            rec(A * (s + 1), B * s, s, k + 1)
    rec(A, B, s2, 2)
    return unit, st
def units():
    out = []
    for s1 in kids(c.A0, c.B0, 942, NS):
        for s2 in kids(c.A0 * (s1 + 1), c.B0 * s1, s1, NS - 1): out.append((s1, s2))
    return out
if __name__ == '__main__':
    U = units()
    print('units', len(U), U[:2], U[-2:])
