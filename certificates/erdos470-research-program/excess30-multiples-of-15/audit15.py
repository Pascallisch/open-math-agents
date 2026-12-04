"""Independent exact search for 4 sigma(Q) = 5(Q+1), using only the Python standard library."""
from collections import Counter
from functools import cache
from itertools import combinations
from math import isqrt, prod

@cache
def prime(n):
    return n >= 2 and (n == 2 or n % 2 and all(n % d for d in range(3, isqrt(n)+1, 2)))

def missing30(support):
    n = 15 * prod(support)
    reachable = {0}
    for d in range(1, 31):
        if n % d == 0:
            reachable |= {v + d for v in reachable if v + d <= 30}
    return 30 not in reachable

def search(small, remaining, after=30):
    # Each coordinate is (prime, least exponent, unbounded).
    counts = Counter()
    hits = set()

    def walk(box, slots, last):
        counts['nodes'] += 1
        h = s = upper_num = upper_den = 1
        splittable = []
        for i, (p, a, free) in enumerate(box):
            power = p**a
            sig = (power*p-1)//(p-1)
            h *= power
            s *= sig
            if free:
                upper_num *= p
                upper_den *= p-1
                splittable.append((power*p, i))
            else:
                upper_num *= sig
                upper_den *= power
        deficit = 5*h - 4*s
        gap = 5*upper_den - 4*upper_num
        if slots == 0:
            if deficit == -5:
                hits.add(h)
            if deficit <= -5 or gap >= 0 or not splittable:
                return
        elif deficit <= 0:
            # At the smallest prefix corner, even one new odd prime forces strict overshoot.
            assert 4*s > 5
            return
        elif slots > 1:
            # All future distinct primes are at least p. The following terminating
            # loop checks the saturated bound before consulting primality.
            assert gap > 0
            p = last + 1 + (last % 2)
            while 4*upper_num*p**slots > 5*upper_den*(p-1)**slots:
                if prime(p):
                    walk(box + ((p, 1, True),), slots-1, p)
                p += 2
            return
        elif gap > 0:
            # Any terminal p must satisfy these two bounds, even when p repeats.
            lo = max(last+1, -((5-4*s)//deficit))
            hi = (5*upper_den-1)//gap
            if hi-lo <= 36 or not splittable:
                for p in range(lo+(lo%2==0), hi+1, 2):
                    if prime(p):
                        counts['terminal_trials'] += 1
                        walk(box + ((p, 1, True),), 0, p)
                return

        # Hold the coordinate with greatest relative uncertainty fixed at its
        # least exponent in one child, increase its lower bound in the other.
        _, i = min(splittable)
        p, e, _ = box[i]
        for state in ((p,e,False), (p,e+1,True)):
            walk(box[:i] + (state,) + box[i+1:], slots, last)

    walk(tuple((p,1,True) for p in small), remaining, after)
    return hits, counts

def main():
    # Exercise the whole final-prime path on an actual odd solution with the wrong small support.
    hits, _ = search((7,11), 1)
    assert 29183 in hits and 29183 == 7*11*379
    assert sum(d for d in range(1,29184) if 29183%d == 0)*4 == 5*(29183+1)
    assert 30 == 21+5+3+1 and all((15*29183)%d == 0 for d in (21,5,3,1))
    # Exercise a repeated exponent on 4 sigma(Q) = 5(Q+1).
    repeated, _ = search((5,619), 0)
    assert 77375 in repeated
    assert 77375 == 5**3*619
    print('Positive controls passed for Q = 29183 and 77375.')
    possible = (7,11,13,17,19,23,29)
    supports = [t for k in range(8) for t in combinations(possible,k) if missing30(t)]
    assert len(supports) == 12
    assert all(set(t) <= {13,17,19,23} and not {13,17} <= set(t) for t in supports)
    for k in range(4):
        counts = Counter()
        hits = set()
        for t in supports:
            found, local = search(t, k)
            counts.update(local)
            hits |= found
        print('large primes', k, 'small supports', len(supports), 'boxes', counts['nodes'],
              'terminal trials', counts['terminal_trials'], 'solutions', sorted(hits), flush=True)
        assert not hits

if __name__ == '__main__':
    main()
