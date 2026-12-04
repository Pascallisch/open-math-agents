"""All-size excess separation in compatible squarefree supports of ranks 22--24."""
from functools import lru_cache
from itertools import combinations
from math import gcd, isqrt, prod

STEM = (5,7,11,17,23,31,37)

@lru_cache(None)
def prime(n):
    return n >= 2 and (n == 2 or n & 1 and all(n % j for j in range(3, isqrt(n) + 1, 2)))

def next_admissible(n, h):
    while not prime(n) or gcd(n + 1, h) > 1:
        n += 2
    return n

def solve(rank):
    formal = actual = None
    formal_at = actual_at = None
    visits = [0] * rank
    decisions = 0
    max_last = 0
    max_eighth = 0
    def visit(h, s, last, left, path):
        nonlocal formal, actual, formal_at, actual_at, decisions, max_last, max_eighth
        visits[left-1] += 1
        if s >= 2*h:
            return
        deficit = 2*h-s
        if left == 1:
            hi = (s-1)//deficit
            hi -= (hi+1)%2
            if hi <= last:
                return
            assert path[:7] == STEM
            max_eighth = max(max_eighth, path[7])
            max_last = max(hi, max_last)
            fake = s-deficit*hi
            if formal is None or fake < formal:
                formal, formal_at = fake, (path, hi)
            # At fixed prefix the largest permitted last prime gives the
            # minimum real excess. Walk only until an improvement is precluded.
            while hi > last and (actual is None or s-deficit*hi < actual):
                if gcd(hi+1,h) == 1 and prime(hi):
                    actual, actual_at = s-deficit*hi, (path, hi)
                    break
                hi -= 2
            return
        # Pop only the first prime from an optimistic compatible tail. At
        # descent we recalculate the entire tail for the tighter prefix.
        first = last+2
        while True:
            p = next_admissible(first,h)
            if p*deficit >= 2*h*left:
                return
            optimistic = [p]
            for _ in range(left-1):
                optimistic.append(next_admissible(optimistic[-1]+2,h))
            if s*prod(q+1 for q in optimistic) <= 2*h*prod(optimistic):
                return
            decisions += 1
            visit(p*h, (p+1)*s, p, left-1, path+(p,))
            first = p+2
    visit(1,1,1,rank,())
    print('rank',rank,'visits',sum(visits),'terminal',visits[0],'max odd terminal',max_last)
    print('forced stem',STEM,'max eighth',max_eighth)
    assert max_eighth < 256 and max_last <= 120651399
    print('least positive with arbitrary odd terminal', formal, formal_at)
    print('least positive with admissible prime terminal', actual, actual_at)
    return actual

def check_interval():
    h = prod(STEM)
    subtotal = prod(p+1 for p in STEM)-h
    proper = sorted(prod(group) for j in range(len(STEM)) for group in combinations(STEM,j))
    rows = [(0,0)]
    for d in proper:
        merged = []
        for a,b in sorted(rows+[(l+d,r+d) for l,r in rows]):
            if merged and a <= merged[-1][1]+1:
                merged[-1] = merged[-1][0], max(b, merged[-1][1])
            else:
                merged.append((a,b))
        rows = merged
    assert sum(proper) == subtotal and (28,subtotal-28) in rows
    assert 28*256 <= subtotal-55 and h <= 42*subtotal-55
    assert 28*120651399 <= 42*subtotal-55
    print('exact stem intervals',rows)

if __name__ == '__main__':
    check_interval()
    for rank in (22,23,24):
        print('verified',solve(rank),flush=True)
