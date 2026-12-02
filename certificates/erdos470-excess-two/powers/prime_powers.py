"""Exhaust one or two new odd prime powers at prescribed positive excess."""
from bisect import bisect_right
from collections import Counter
from itertools import compress
from math import gcd, isqrt
import sys


def prime_table(high):
    sieve = bytearray([1]) * (high + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(high) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((high-p*p)//p + 1)
    return list(compress(range(high+1), sieve))


def final_powers(m, s, e, lower, counts):
    """Return all integer odd base/exponent candidates. No primality assumption needed to filter."""
    d = 2*m - s
    assert d > 0 and 0 < e < s
    out = []
    q, rem = divmod(s-e, d)
    if rem == 0 and q > lower and q % 2 and gcd(m, q) == 1:
        out.append((q, 1))
    q = s//d + 1
    if q <= lower or q % 2 == 0 or gcd(m, q) != 1:
        return out
    h = 2*m-d*q
    if h <= 0:
        return out
    counts['final repeated-base divisions'] += 1
    z, rem = divmod(s + e*(q-1), h)
    if rem:
        return out
    b = 0
    while z % q == 0:
        z //= q
        b += 1
    if z == 1 and b >= 2:
        out.append((q,b))
    return out


def families(m, s, e, primes, counts):
    """Assume n is to have odd fresh prime bases. m itself may be even for controls."""
    d = 2*m-s
    assert d>0 and 0<e<s
    out = [(q,b) for q,b in final_powers(m,s,e,1,counts)]
    low = bisect_right(primes, max(2, s//d))
    high = bisect_right(primes, (4*m-1)//d)
    for p in primes[low:high]:
        if m % p == 0:
            continue
        gap = d*p-2*m
        assert gap != 0  # p is odd and coprime to m
        if gap < 0:
            xlimit = (s-1)//(-gap)
        else:
            qmax = (2*m*(p-1)-1)//gap
            if qmax <= p:
                continue
            xlimit = 2*p*qmax*(s*s+e)
        counts['first primes'] += 1
        a, x = 1, p
        while x <= xlimit:
            sa = s * ((p*x-1)//(p-1))
            if sa >= 2*m*x:
                break
            counts['first prime powers'] += 1
            for q, b in final_powers(m*x,sa,e,p,counts):
                out.append((p,a,q,b))
            a += 1
            x *= p
    return out


def control():
    # Compare the arithmetic test to direct multiplication on bounded bases and exponents.
    pairs = {4:7, 8:15, 16:31, 32:63, 39:56, 77:96, 9:13, 25:31, 45:78, 105:192, 245:399, 315:624}
    small = [3,5,7,11,13,17,19,23,29,31]
    witnessed = set()
    for m,s in pairs.items():
        primes = prime_table((4*m)//(2*m-s))
        for e in range(1,s):
            expected = set()
            for p in small:
                if m%p==0:
                    continue
                for a in range(1,5):
                    x = p**a
                    sa = s*((p*x-1)//(p-1))
                    if sa-2*m*x == e:
                        expected.add((p,a))
                    for q in small:
                        if q<=p or m%q==0:
                            continue
                        for b in range(1,5):
                            y=q**b
                            if sa*((q*y-1)//(q-1))-2*m*x*y == e:
                                expected.add((p,a,q,b))
            observed = {t for t in families(m,s,e,primes,Counter())
                        if all(q in small for q in t[::2]) and max(t[1::2])<=4}
            assert observed == expected, (m,s,e,observed,expected)
            witnessed.update((len(t)//2, *[int(b>1) for b in t[1::2]]) for t in expected)
    assert len(witnessed) == 6
    print('control exponent patterns',sorted(witnessed))


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    seeds=[tuple(map(int,line.split())) for line in sys.stdin if line.strip()]
    counts=Counter()
    primes=prime_table(max((4*m-1)//(2*m-s) for m,s in seeds))
    for m,s in seeds:
        assert m%2==1 and gcd(m,s)==1
        for t in families(m,s,2,primes,counts):
            counts['integral final systems']+=1
            print('integral base system',m,t)
    print('seeds',len(seeds),'checks',dict(counts))


if __name__=='__main__':
    if '--control' in sys.argv:control()
    else:main()
