"""Check every integer in the exact pair windows. Read check --seeds on stdin."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from itertools import compress
from math import gcd, isqrt, prod
import sys


def prime_table(high):
    bits = bytearray([1]) * (high + 1)
    bits[:2] = b'\0\0'
    for p in range(2, isqrt(high) + 1):
        if bits[p]:
            bits[p*p::p] = bytes((high-p*p)//p+1)
    return list(compress(range(high + 1), bits))


def factor(n):
    blocks = {}
    p = 3
    assert n % 2
    while p*p <= n:
        while n % p == 0:
            blocks[p] = blocks.get(p, 0) + 1
            n //= p
        p += 2
    if n > 1:
        blocks[n] = blocks.get(n, 0) + 1
    return blocks


def sigma(blocks):
    return prod(sum(p**j for j in range(a+1)) for p,a in blocks.items())


def check_pair(m, s, last, counts):
    deficit = 2*m - s
    low = max(last, s//deficit) + 1
    numerator = s*(s+deficit) - 2*deficit
    high = (s + isqrt(numerator))//deficit
    if low > high:
        return
    counts['windows'] += 1
    counts['coordinates'] += high-low+1
    common = gcd(s, deficit)
    assert 2 % common == 0
    a,b,e = s//common, deficit//common, 2//common
    # Work directly around the pole, then enumerate the admissible sums p+q.
    split = min(high+1, low + max(1, (a//b)//isqrt(b)))
    for p in range(low, split):
        q,r = divmod(a*(p+1)-e, b*p-a)
        assert r or q <= p, (m,p,q)
    counts['divisions'] += split-low
    if split > high:
        return

    first_sum = 2*split
    last_sum = max(v + (a*(v+1)-e)//(b*v-a) for v in (split,high))
    residue = (e*pow(a,-1,b)-1) % b if b>1 else 0
    start = first_sum + (residue-first_sum) % b
    for total in range(start, last_sum+1, b):
        product,r = divmod(a*(total+1)-e,b)
        assert not r
        discriminant = total*total-4*product
        if discriminant <= 0:
            continue
        root = isqrt(discriminant)
        if root*root == discriminant and (total-root)%2 == 0:
            p,q = (total-root)//2, (total+root)//2
            assert not (split <= p <= high and p < q), (m,p,q)
    if start <= last_sum:
        counts['discriminants'] += (last_sum-start)//b+1


def example():
    # A prime product sampled near the final rational target. Its excess
    # is independently reconstructed from the displayed prime factorization.
    seed = {3:4,5:2,17:2,61:1}
    p1,p2,q = 77983,155117563,345621415475137
    assert all(factor(v) == {v:1} for v in (p1,p2,q))
    m = prod(p**a for p,a in seed.items())*p1*p2
    s = sigma(seed)*(p1+1)*(p2+1)
    n, total = m*q, s*(q+1)
    target = Fraction(s-2,2*m-s)
    assert target-q == Fraction(31270,1249433)
    assert n == 149249973033469563686116200880414425
    assert total-2*n == 62542 and gcd(n,total)==1
    excess_divisors = (17,305,9333,52887)
    assert sum(excess_divisors)==total-2*n and all(n%v==0 and v<n for v in excess_divisors)
    print('illustrative product', n, 'excess', total-2*n, 'required final factor minus actual',target-q)


def verify():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    seeds = [tuple(map(int,line.split())) for line in sys.stdin if line.strip()]
    assert len(seeds) == len(set(seeds)) == 72
    first_primes = prime_table(max((6*m-1)//(2*m-s) for m,s in seeds))
    counts = Counter()
    for m,s in seeds:
        blocks = factor(m)
        assert max(blocks.values())>1 and sigma(blocks)==s
        d = 2*m-s
        assert 2_000_000<m<=40_000_000 and d>0 and s>=120*d and gcd(m,s)==1
        assert (s-2)%d
        check_pair(m,s,1,counts)
        for p in first_primes[bisect_right(first_primes,s//d):]:
            if s*(p+1)**3 <= 2*m*p**3:
                break
            if gcd(p,m*s)>1 or gcd(p+1,m)>1:
                continue
            counts['first-prime extensions'] += 1
            check_pair(m*p,s*(p+1),p,counts)
    assert counts == {'windows':10209, 'coordinates':2116546214, 'divisions':6503383,
                      'discriminants':6373773, 'first-prime extensions':10138}
    print('integer pair replay',dict(counts))
    example()


if __name__ == '__main__':
    verify()
