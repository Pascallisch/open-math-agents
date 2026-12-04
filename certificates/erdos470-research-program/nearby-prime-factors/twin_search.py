"""Replay the first four positive odd cofactor residues on each twin-prime pair."""
from functools import cache
from math import gcd, isqrt, prod
from sympy import factorint


@cache
def certified_prime(p):
    if p == 2:
        return True
    if p < 2 or p % 2 == 0:
        return False
    factors = verified_factorization(p-1)
    for q, _ in factors:
        # Full factorization of p-1 and an order witness for each prime power.
        for a in range(2, p):
            if pow(a, p-1, p) == 1 and gcd(pow(a, (p-1)//q, p)-1, p) == 1:
                break
        else:
            raise ValueError(f'Cannot certify purported prime {p}')
    return True


def verified_factorization(n):
    factors = [(int(p), int(e)) for p, e in factorint(n).items()]
    assert all(e >= 1 and certified_prime(p) for p, e in factors)
    assert prod(p**e for p, e in factors) == n
    return factors


def run(limit=100_000):
    prime = bytearray([1]) * (limit+1)
    prime[:2] = b'\0\0'
    for p in range(2, isqrt(limit)+1):
        if prime[p]:
            for z in range(p*p, limit+1, p):
                prime[z] = 0
    pairs = invertible = coprime = hits = 0
    for u in range(3, limit-1, 2):
        v = u+2
        if not (prime[u] and prime[v]):
            continue
        pairs += 1
        n = (u*v)**2
        total = (u*u+u+1)*(v*v+v+1)
        if gcd(n, total) != 1:
            continue
        invertible += 1
        start = -pow(n, -1, total) % total
        if start % 2 == 0:
            start += total
        for j in range(4):
            a = start + 2*j*total
            assert a % 2 == 1 and (2*a*n+2) % total == 0
            if gcd(a,n) != 1:
                continue
            coprime += 1
            sigma = prod((p**(e+1)-1)//(p-1) for p,e in verified_factorization(a))
            if sigma*total == 2*a*n+2:
                hits += 1
                print('CANDIDATE', a*n, 'cofactor', a, 'squares', u, v, flush=True)
    print('twin pairs', pairs, 'invertible', invertible, 'coprime cofactors', coprime, 'hits', hits)


if __name__ == '__main__':
    run()
