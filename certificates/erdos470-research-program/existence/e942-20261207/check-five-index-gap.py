"""Enclose every index on up to five fresh primes by exact intervals."""
from fractions import Fraction
from math import gcd, isqrt, prod

BASE = 317**4 * 631
B = 104 * (317**5 - 1) // 316 * 632
C = 105 * BASE
P0 = 947
# This tolerance is absolute in the abundancy index of the fresh component.
SCALE = 10**9
SAT_NUM = B * SCALE * P0**4
SAT_DEN = (C*SCALE - B) * (P0 - 1)**4 - SAT_NUM
MAX_P = 1 + SAT_NUM // SAT_DEN
PRIMES = [n for n in range(943, MAX_P + 1) if all(n % d for d in range(2, isqrt(n)+1))]
assert SAT_DEN > 0 and MAX_P == 1666 and PRIMES[0] == P0


def below(num, den):
    """The entire interval lies below C/B - 1/SCALE."""
    return B * SCALE * num < (C * SCALE - B) * den


def above(num, den):
    """The entire interval lies above C/B + 1/SCALE."""
    return B * SCALE * num > (C * SCALE + B) * den


class Census:
    def __init__(self, cap, forbidden):
        self.cap = cap
        self.forbidden = forbidden
        self.prime_boxes = 0
        self.height_boxes = 0
        self.finite_boxes = []
        self.unresolved = []
        self.window = {}
        for p in PRIMES:
            self.window[p] = []
            for first in range(1, cap+1):
                e = first
                while True:
                    d = p**e
                    n = (p*d - 1)//(p-1)
                    if gcd(n, forbidden) == 1 or first < cap:
                        break
                    e += 1
                if gcd(n, forbidden) != 1:
                    continue
                if first == cap:
                    self.window[p].append((e, n, d, p, p-1, True))
                else:
                    self.window[p].append((e, n, d, n, d, False))

    def powers(self, scope, level, ln, ld, un, ud, used, has_tail):
        if level == 5:
            self.height_boxes += 1
            if has_tail:
                self.unresolved.append((scope, used))
            else:
                self.finite_boxes.append((scope, used))
            return
        p = scope[level]
        rem = scope[level+1:]
        low_n = prod(x+1 for x in rem)
        low_d = prod(rem)
        high_n = low_d
        high_d = prod(x-1 for x in rem)
        for e,lo,dl,hi,dh,tail in self.window[p]:
            if above(ln*lo*low_n, ld*dl*low_d):
                break
            if below(un*hi*high_n, ud*dh*high_d):
                continue
            self.powers(scope,level+1,ln*lo,ld*dl,un*hi,ud*dh,used+(e,),has_tail or tail)

    def bases(self, scope=(), start=0, ln=1, ld=1, un=1, ud=1):
        left=5-len(scope)
        if left == 0:
            self.prime_boxes += 1
            self.powers(scope,0,1,1,1,1,(),False)
            return
        for i in range(start,len(PRIMES)-left+1):
            p=PRIMES[i]
            earlier=PRIMES[i+1:i+left]
            later=PRIMES[-(left-1):] if left>1 else ()
            if below(un*p*prod(earlier), ud*(p-1)*prod(x-1 for x in earlier)):
                break
            if above(ln*(p+1)*prod(x+1 for x in later), ld*p*prod(later)):
                continue
            self.bases(scope+(p,),i+1,ln*(p+1),ld*p,un*p,ud*(p-1))

def extremal_endpoints(census):
    target = Fraction(C,B)
    lower,upper = None,None
    for support,exponents in census.finite_boxes+census.unresolved:
        lo = prod(Fraction(p**(e+1)-1,(p-1)*p**e) for p,e in zip(support,exponents))
        hi = prod(Fraction(p,p-1) if e>=census.cap else Fraction(p**(e+1)-1,(p-1)*p**e)
                  for p,e in zip(support,exponents))
        data=(support,exponents)
        if hi<target and (lower is None or hi>lower[0]):
            lower=(hi,data)
        elif lo>target and (upper is None or lo<upper[0]):
            upper=(lo,data)
        assert hi<target or lo>target
    assert lower and upper
    assert target-lower[0]<Fraction(1,SCALE) and upper[0]-target<Fraction(1,SCALE)
    return lower,upper


if __name__ == '__main__':
    for forbidden in (1,105*317*631):
        c=Census(5,forbidden)
        c.bases()
        result=extremal_endpoints(c)
        print("forbidden output factors",forbidden,"base cap",MAX_P,"supports",c.prime_boxes)
        print("finite and unbounded boxes entering the band",len(c.finite_boxes),len(c.unresolved))
        target = Fraction(C,B)
        lower, upper = result[0][0], result[1][0]
        if forbidden == 1:
            assert B*min(target-lower, upper-target) > 649
        else:
            assert lower == Fraction(1320593665815366731,1314235362633715200)
            assert upper == Fraction(1125556954506383683912571457827778323456,
                                     1120137700522954513225443588728975431369)
            assert B*min(target-lower, upper-target) > 16000
            lower_target = target - Fraction(1,B*P0**6)
            assert 1-lower/lower_target > Fraction(1,41034601544)
        for value,signature in result:
            print("index",value,"support and heights (last category extends to infinity)",signature)
            print("signed difference",value-Fraction(C,B))
