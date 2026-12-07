"""Exact outer prime bounds and exponent boxes for the shift-one target."""
from itertools import combinations
from math import isqrt, prod

BASE = 317**4 * 631
B = 104 * (317**5 - 1) // 316 * 632
C = 105 * BASE
P0 = 947
MIN_U = P0**5
SAT_NUM = B * P0**4
SAT_DEN = (C - 1) * (P0 - 1)**4 - SAT_NUM
MAX_P = 1 + SAT_NUM // SAT_DEN
PRIMES = [n for n in range(943, MAX_P + 1) if all(n % d for d in range(2, isqrt(n)+1))]
assert SAT_DEN > 0 and MAX_P == 1666 and PRIMES[0] == P0


def below(num, den):
    """A strict upper index bound is at or below the least possible exact index."""
    return B * MIN_U * num <= (C * MIN_U - 1) * den


def above(num, den):
    """A lower bound on the index is at least C/B."""
    return B * num >= C * den


class Census:
    def __init__(self, cap):
        self.cap = cap
        self.prime_boxes = 0
        self.height_boxes = 0
        self.finite_hits = []
        self.unresolved = []
        self.window = {}
        for p in PRIMES:
            self.window[p] = []
            for e in range(1, cap+1):
                d = p**e
                n = (p*d - 1)//(p-1)
                if e == cap:
                    self.window[p].append((n, d, p, p-1, True))
                else:
                    self.window[p].append((n, d, n, d, False))

    def powers(self, scope, level, ln, ld, un, ud, used, has_tail):
        if level == 5:
            self.height_boxes += 1
            if has_tail:
                self.unresolved.append((scope, used))
            elif B*ln == C*ld-1:
                self.finite_hits.append((scope, used))
            return
        p = scope[level]
        rem = scope[level+1:]
        low_n = prod(x+1 for x in rem)
        low_d = prod(rem)
        high_n = low_d
        high_d = prod(x-1 for x in rem)
        for e,(lo,dl,hi,dh,tail) in enumerate(self.window[p],start=1):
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

if __name__ == '__main__':
    c=Census(5)
    c.bases()
    print("base upper bound, number of allowed primes",MAX_P,len(PRIMES))
    print("unpruned prime supports, terminal exponent boxes",c.prime_boxes,c.height_boxes)
    print("exact finite hits",c.finite_hits)
    print("unresolved unbounded boxes",c.unresolved[:12],"total",len(c.unresolved))
