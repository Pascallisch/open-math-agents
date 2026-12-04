"""Screen every possible two-adic exponent at fixed excess and odd output, using integer arithmetic."""

import argparse
import json
import os
import subprocess
from functools import lru_cache
from collections import Counter
from math import isqrt
from pathlib import Path

from sympy import divisors, factorint, isprime, primerange

SMALL = tuple(map(int, primerange(3, 250)))


def sigma_certified_small(n):
    factors = factorint(n)
    value = 1
    rebuilt = 1
    for prime, exponent in factors.items():
        p, e = int(prime), int(exponent)
        # SymPy uses a deterministic primality test below 2^64. Larger factors
        # are left for the independent exact prime prover, never accepted here.
        if p >= 1 << 64 or not isprime(p):
            raise ValueError('factor needs a separate primality certificate')
        rebuilt *= p**e
        value *= (p**(e+1)-1)//(p-1)
    assert rebuilt == n
    return value


@lru_cache(None)
def exact_prime(p):
    if not isprime(p):
        return False
    if p < 1 << 64:
        return True
    gp = os.environ.get('PARI_GP','gp')
    result = subprocess.run([gp, '-qf'], input=f'print(isprime({p}));\n',
                            text=True,capture_output=True,check=True,timeout=60)
    assert not result.stderr and result.stdout.strip() in ('0','1')
    return result.stdout.strip() == '1'


def exact_equation(n, c, s, j):
    """Actual small blocks and all eligible large linear divisors exhaust a solution."""
    rest = n
    required = (s << (j+1))
    for p in primerange(3, max(250,isqrt(2*s)+1)+1):
        if rest % p:
            continue
        block = 1
        while rest % p == 0:
            rest //= p
            block = block*p + 1
        if required % block:
            return False
        required //= block
    if rest == 1:
        return required == 1
    valuation = (required & -required).bit_length()-1
    for d in divisors(required >> valuation):
        for a in range(1,valuation+1):
            p = (int(d) << a)-1
            if p <= 249 or p > rest or rest % p or p == n or (n == c*p and c % p):
                continue
            if not exact_prime(p):
                continue
            # Every remaining allowed prime must occur exactly once.
            rest //= p
            if rest % p == 0 or required % (p+1):
                return False
            required //= p+1
    return rest == required == 1


def independent_linear_rows(c, odd_part, limit, log_bound):
    for d in map(int, divisors(odd_part)):
        cap = min(limit+1, 2*log_bound + isqrt(2*limit*(d-1).bit_length()) + 1)
        for a in range(1, cap+1):
            p = (d << a) - 1
            if p < 3 or any(p != s and p % s == 0 for s in SMALL):
                continue
            # Possible composite labels can only add to the upper bound.
            yield a, d, p


def search_pair(c, s):
    log_bound = (2*c*s-1).bit_length()
    limit = 25*log_bound**2
    budget = [2*(s-1).bit_length()]*(limit+1)
    if s == c:
        for j in range(1,limit+1):
            budget[j] += j//2 + 2
    elif s % c == 0:
        factor_powers = [int(e) for e in factorint(s//c).values()]
        from math import gcd
        if gcd(*factor_powers) > 1:
            # Distinct dependent charged primes cannot both occur.
            for j in range(1,limit+1):
                budget[j] += j//2
    for a, d, p in independent_linear_rows(c, s, limit, log_bound):
        # q=N/c with a fresh exact linear prime would make c perfect.
        # All selected c are checked separately. Overcounting smaller dependent labels is safe.
        target = c % p
        residue = s % p
        for j in range(1,limit+1):
            residue += residue
            if residue >= p:
                residue -= p
            if residue == target and not (j == a and c*d == s):
                budget[j] += a

    final = []
    negative = 0
    for j in range(1, limit+1):
        n = (s << j)-c
        if n <= 1:
            negative += 1
        elif budget[j] >= j+1:
            final.append(j)
    return limit, negative, final


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('c',type=int)
    parser.add_argument('odd_limit',type=int)
    parser.add_argument('output',type=Path)
    args = parser.parse_args()
    c = args.c
    assert c > 0 and c%2 and sigma_certified_small(c) != 2*c
    counts = Counter()
    survivors, equations, unresolved = [], [], []
    for s in range(1,args.odd_limit+1,2):
        bound, small, left = search_pair(c,s)
        counts['output_values'] += 1
        counts['j_tested'] += bound
        counts['nonpositive_or_one'] += small
        counts['remaining'] += len(left)
        for j in left:
            n=(s << j)-c
            survivors.append([s,j])
            if exact_equation(n,c,s,j):
                equations.append([s,j,n])
    args.output.write_text(json.dumps(dict(c=c,maximum_odd_part=args.odd_limit,counts=counts,
         survivors=survivors,equations=equations,unresolved=unresolved), separators=(',',':'))+'\n')
    print(c, args.odd_limit, dict(counts), 'largest final j',max((j for s,j in survivors),default=0),
          'equations',equations,'unresolved',len(unresolved), flush=True)


if __name__ == '__main__':
    main()
