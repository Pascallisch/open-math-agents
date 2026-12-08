"""Exact decision for positive-height, distinct fresh prime pairs at a fixed prefix."""
from bisect import bisect_right
from math import isqrt, prod


def primes_through(limit):
    keep = bytearray([1]) * (limit + 1)
    keep[:2] = bytes(2)
    for q in range(2, isqrt(limit) + 1):
        if keep[q]:
            keep[q*q::q] = bytes(1 + (limit - q*q)//q)
    return [q for q in range(2, limit + 1) if keep[q]]


def decide(A, B, c, H=1):
    assert B > A > c > 0
    d = B-A
    # The only critical integer is excluded here, including a possible exact pole.
    lo = A//d + 1
    assert H % lo == 0 or any(lo % t == 0 for t in range(2, isqrt(lo)+1))
    p0 = lo + 1
    assert d*p0>B
    r_max = (B*(p0-1)-1)//(d*p0-B)
    primes = primes_through(r_max)
    hits = []
    pairs = powers = 0
    for i,p in enumerate(primes):
        if p < p0 or H % p == 0:
            continue
        if A*p*p <= B*(p-1)**2:
            break
        ru = (B*(p-1)-1)//(d*p-B)
        for r in primes[i+1:bisect_right(primes, ru)]:
            if H % r == 0:
                continue
            alpha = A*p*r-B*(p-1)*(r-1)
            assert alpha>0
            M = (p-1)*(r-1)*(A*B+c*alpha)
            pairs += 1
            U = p
            a = 1
            while alpha*U <= M+A*r:
                f = alpha*U-A*r
                powers += 1
                if f > 0 and M % f == 0:
                    V, rem = divmod(M//f+A*p, alpha)
                    if rem==0 and V>=r:
                        v = V
                        b = 0
                        while v % r == 0:
                            v //= r
                            b += 1
                        if v == 1:
                            assert A*((p*U-1)//(p-1))*((r*V-1)//(r-1)) == B*U*V+c
                            hits.append((p,a,r,b))
                U *= p
                a += 1
    return pairs, powers, hits


if __name__ == '__main__':
    controls = decide(715,942,150)[2]
    assert (5,2,17,3) in controls
    print('planted mixed-height control',controls,flush=True)
    core = [631,967,997,1051,1237,100003]
    H=317**4*prod(core)
    A=104*sum(317**i for i in range(5))*prod(q+1 for q in core)
    B=105*H
    assert (A//(B-A),B//(B-A)) == (978,979) and 979 == 11*89
    pairs, powers, hits = decide(A,B,157,H)
    print('physical prime pairs',pairs,'positive powers tested',powers,'hits',hits,flush=True)
