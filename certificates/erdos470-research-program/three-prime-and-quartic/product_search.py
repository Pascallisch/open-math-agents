"""Search all three fresh singleton primes for a fixed deficient core at excess two."""
import json
from argparse import ArgumentParser
from math import gcd, isqrt

from sympy import divisor_sigma, factorint, isprime, primerange


def pair_search(h, s, excess, lower):
    """Partition by p, then invert the product in its necessary residue class."""
    d = 2*h - s
    assert d > 0 and 0 < excess < s
    g = gcd(d, s)
    if excess % g:
        return [], (0, 0)
    c = s*s + d*(s-excess)
    start = max(lower + 1, s//d + 1)
    end = (s + isqrt(c))//d
    if start > end:
        return [], (0, 0)
    modulus = s//g
    spread = 1 + isqrt(s**3//(d**3*modulus))
    split = min(end + 1, max(start, s//d + 1 + spread))
    hits = []
    steps = 0
    for p in range(start, split):
        steps += 1
        q, rem = divmod(s*(p+1)-excess, d*p-s)
        if rem == 0 and q > p and isprime(p) and isprime(q):
            hits.append((p,q))
    products = 0
    if split <= end:
        # pq decreases up to the point p=q. Evaluate it at the splitting point.
        zmax = split*(s*(split+1)-excess)//(d*split-s)
        z0 = -(excess//g)*pow(d//g, -1, modulus) % modulus
        for z in range(z0, zmax+1, modulus):
            products += 1
            u = (d*z+excess)//s - 1
            delta = u*u-4*z
            if delta <= 0 or u <= 0:
                continue
            v = isqrt(delta)
            if v*v == delta and (u-v)%2 == 0:
                p, q = (u-v)//2, (u+v)//2
                if p >= split and q > p and isprime(p) and isprime(q):
                    assert s*(p+1)*(q+1)-2*h*z == excess
                    hits.append((p,q))
    return hits, (steps,products)


def check_core(core):
    s = int(divisor_sigma(core))
    d = 2*core - s
    assert core%2 and s > 2 and d > 0
    lo = max(max(factorint(core)) + 1, s//d + 1, 48)
    hi = lo
    while s*(hi+1)**3 > 2*core*hi**3:
        hi *= 2
    a,b = lo,hi
    while a < b:
        m = (a+b)//2
        if s*(m+1)**3 > 2*core*m**3:
            a=m+1
        else:
            b=m
    primes = eligible = steps = residues = 0
    for r in primerange(lo,a):
        primes += 1
        h, sigma = core*r, s*(r+1)
        if gcd(h, sigma) != 1:
            continue
        eligible += 1
        hits, (one,two) = pair_search(h, sigma, 2, r)
        steps += one
        residues += two
        if hits:
            for p,q in hits:
                print('HIT',core,r,p,q,flush=True)
            raise RuntimeError('Candidate requires referee review')
    print(json.dumps(dict(core=core, first_allowed=lo, first_abundance_exclusion=a,
                    primes=primes,eligible=eligible,small_p=steps,products=residues,
                    solutions=0)),flush=True)


if __name__ == '__main__':
    cli = ArgumentParser()
    cli.add_argument('cores', type=int, nargs='+')
    args = cli.parse_args()
    assert (107,3739) in pair_search(315,624,90,47)[0]
    for h in args.cores:
        check_core(h)
