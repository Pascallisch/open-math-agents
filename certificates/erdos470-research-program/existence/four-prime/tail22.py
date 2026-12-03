"""Direct odd weird-number search on 3^a 5^b times four new primes > 22."""
from fractions import Fraction
from math import gcd, isqrt
from itertools import combinations
import json
from pathlib import Path


def prime(n):
    if n < 2:
        return False
    return all(n % j for j in range(2, isqrt(n) + 1))


def primes_in(lo, hi):
    return (n for n in range(max(lo, 2), hi + 1) if prime(n))


def root_cap(num, den, k):
    """Largest z with num (z+1)^k > den z^k for num<den."""
    assert 0 < num < den
    hi = (k + 1) * den // (den - num) + 1
    while num * (hi + 1) ** k > den * hi ** k:
        hi *= 2
    lo = 0
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if num * (mid + 1) ** k > den * mid ** k:
            lo = mid
        else:
            hi = mid
    return lo


def eligible(t, prod, sig):
    return t % 3 == 1 and gcd(15 * prod * t, sig * (t + 1)) in (1, 11)


def triples():
    def visit(tail, prod, sig):
        if len(tail) == 3:
            yield tail, prod, sig
            return
        upper = root_cap(15 * sig, 16 * prod, 4 - len(tail))
        for t in primes_in(tail[-1] + 1 if tail else 23, upper):
            if eligible(t, prod, sig):
                yield from visit(tail + (t,), prod * t, sig * (t + 1))
    return list(visit((), 1, 1))


def axes(rows):
    # Lower bound for K/(16 M) over all positive limiting crossings.
    bound = None
    near = None
    for tail, prod, sig in rows:
        k = 15 * sig - 16 * prod
        assert k
        if k > 0:
            gap = Fraction(k, 16 * prod)
            control = [*tail, 'infinity']
        else:
            q = (15 * sig - 1) // -k
            if q <= tail[-1]:
                continue
            gap = Fraction(15 * sig * (q+1) - 16 * prod * q, 16 * prod * q)
            control = [*tail, q]
        if bound is None or gap < bound:
            bound = gap
            near = control
    # N >= 15, giving E/(2N) <= 11/15, but x,y large need their product.
    # (1+gap)(1-1/x)(1-1/y) = 1+165/(Mxy).
    threshold = 2
    while (1 + bound) * (threshold - 1) ** 2 <= threshold ** 2 + 165:
        threshold += threshold.bit_length() if threshold<100 else threshold//2
    sharp = threshold
    lo = 1
    while sharp - lo > 1:
        mid = (sharp + lo) // 2
        if (1 + bound) * (mid - 1) ** 2 > mid**2 + 165:
            sharp = mid
        else:
            lo = mid
    return bound, near, sharp


def powers(base, upper, start=1):
    val = base**start
    while val <= upper:
        yield start, val
        start += 1
        val *= base


def search(rows, threshold):
    counts = {'axes':0, 'triples':0, 'quotients':0, 'integer':0}
    examples = []
    for fixed, free in ((3, 5), (5, 3)):
        for fixed_exp0, fixed_power0 in powers(fixed, threshold - 1, 2):
            a0 = fixed_exp0 - 1
            if (fixed == 3 and a0 % 4 == 3) or (fixed == 5 and a0 % 2):
                continue
            counts['axes'] += 1
            for tail, prod, sig in rows:
                h = (fixed_power0 // fixed) * prod
                s = (fixed_power0 - 1) // (fixed - 1) * sig
                if gcd(2*h,s) not in (1,2,11,22):
                    continue
                counts['triples'] += 1
                D = free*s - 2*(free-1)*h
                assert D != 0
                # z=free^e, denominator s-Dz, q=(free*s*z-s-(free-1)*22)/(s-Dz)
                F = (free-1)*(2*h*s - 22*D)
                assert F > 0
                bound = (s-1)//D if D>0 else (F-s)//(-D)
                for e,z in powers(free,bound):
                    if (free==3 and (e%4==3 or free*z < threshold)) or (free==5 and e%2):
                        continue
                    counts['quotients'] += 1
                    q,rem=divmod(free*s*z-s-(free-1)*22, s-D*z)
                    if rem == 0 and q > tail[-1]:
                        counts['integer']+=1
                        a,b=(a0,e) if fixed==3 else (e,a0)
                        assert (3**(a+1)-1)//2*((5**(b+1)-1)//4)*sig*(q+1)==2*(3**a*5**b*prod*q)+22
                        examples.append({'a':a,'b':b, 'tail':[*tail,q], 'qprime':prime(q)})
    return counts,examples


def main():
    rows=triples()
    bound,near,threshold=axes(rows)
    cnt,candidates=search(rows,threshold)
    all_reps=[a for k in (2,4) for a in combinations(range(1,23,2),k) if sum(a)==22]
    d={'splits':len(rows),'max_primes':[max(r[0][i] for r in rows) for i in range(3)],'min_gap_lower_bound':str(bound),'near':near,'axis_threshold':threshold,'counts':cnt,'candidates':candidates,'representations22':all_reps}
    print(json.dumps(d,indent=2))
    if any(c['qprime'] for c in candidates):
        Path(__file__).with_name('ALERT22.json').write_text(json.dumps(d,indent=2))

if __name__ == '__main__':
    main()
