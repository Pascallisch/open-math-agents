"""Five-block abundancy gap, parametrised (adapted from the director's check-five-index-gap.py, same algorithm).
Usage: gap.py G631(0/1) forbid157(0/1)"""
from fractions import Fraction
from math import gcd, isqrt, prod
import sys, json
def run(with631, f157):
    BASE = 317**4 * (631 if with631 else 1)
    B = 104 * ((317**5 - 1) // 316) * (632 if with631 else 1)
    C = 105 * BASE
    forbidden = 105 * 317 * (631 if with631 else 1) * (157 if f157 else 1)
    P0 = 947; SCALE = 10**9
    SAT_NUM = B * SCALE * P0**4
    SAT_DEN = (C*SCALE - B) * (P0 - 1)**4 - SAT_NUM
    assert SAT_DEN > 0
    MAX_P = 1 + SAT_NUM // SAT_DEN
    PRIMES = [n for n in range(943, MAX_P + 1) if all(n % d for d in range(2, isqrt(n)+1))]
    below = lambda num, den: B * SCALE * num < (C * SCALE - B) * den
    above = lambda num, den: B * SCALE * num > (C * SCALE + B) * den
    cap = 5; window = {}
    for p in PRIMES:
        window[p] = []
        for first in range(1, cap+1):
            e = first
            while True:
                d = p**e; n = (p*d - 1)//(p-1)
                if gcd(n, forbidden) == 1 or first < cap: break
                e += 1
            if gcd(n, forbidden) != 1: continue
            if first == cap: window[p].append((e, n, d, p, p-1, True))
            else: window[p].append((e, n, d, n, d, False))
    boxes = []
    def powers(scope, level, ln, ld, un, ud, used):
        if level == 5: boxes.append((scope, used)); return
        p = scope[level]; rem = scope[level+1:]
        low_n = prod(x+1 for x in rem); low_d = prod(rem); high_n = low_d; high_d = prod(x-1 for x in rem)
        for e, lo, dl, hi, dh, tail in window[p]:
            if above(ln*lo*low_n, ld*dl*low_d): break
            if below(un*hi*high_n, ud*dh*high_d): continue
            powers(scope, level+1, ln*lo, ld*dl, un*hi, ud*dh, used+(e,))
    def bases(scope=(), start=0, ln=1, ld=1, un=1, ud=1):
        left = 5-len(scope)
        if left == 0: powers(scope, 0, 1, 1, 1, 1, ()); return
        for i in range(start, len(PRIMES)-left+1):
            p = PRIMES[i]; earlier = PRIMES[i+1:i+left]; later = PRIMES[-(left-1):] if left > 1 else ()
            if below(un*p*prod(earlier), ud*(p-1)*prod(x-1 for x in earlier)): break
            if above(ln*(p+1)*prod(x+1 for x in later), ld*p*prod(later)): continue
            bases(scope+(p,), i+1, ln*(p+1), ld*p, un*p, ud*(p-1))
    bases()
    T = Fraction(C, B); lower = upper = None
    for support, ex in boxes:
        lo = prod(Fraction(p**(e+1)-1, (p-1)*p**e) for p, e in zip(support, ex))
        hi = prod(Fraction(p, p-1) if e >= cap else Fraction(p**(e+1)-1, (p-1)*p**e) for p, e in zip(support, ex))
        assert hi < T or lo > T
        if hi < T and (lower is None or hi > lower[0]): lower = (hi, support, ex)
        elif lo > T and (upper is None or lo < upper[0]): upper = (lo, support, ex)
    assert T - lower[0] < Fraction(1, SCALE) and upper[0] - T < Fraction(1, SCALE)
    return dict(B=B, C=C, G=BASE, forbidden=forbidden, MAX_P=MAX_P, boxes=len(boxes), T=T, L=lower[0], Lsup=lower[1:], U=upper[0], Usup=upper[1:])
if __name__ == '__main__':
    r = run(int(sys.argv[1]), int(sys.argv[2]))
    print({k: (str(v) if isinstance(v, Fraction) else v) for k, v in r.items()})
    print("T-L =", float(r['T']-r['L']), " U-T =", float(r['U']-r['T']))
