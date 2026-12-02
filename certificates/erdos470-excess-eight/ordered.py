"""Search all odd weird numbers with divisor sum 2n+8 up to a size bound."""
from argparse import ArgumentParser
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt

EXCESS = 8

@lru_cache(maxsize=100_000)
def prime(p):
    if p < 2 or p % 2 == 0:
        return p == 2
    return all(p % d != 0 for d in range(3, isqrt(p) + 1, 2))

@lru_cache(maxsize=250_000)
def lower_size(last, count, needs_euler):
    """Relax divisibility filters; minimize with exponent one on the largest base."""
    if count == 0:
        return 1
    product = 1
    p = last
    for _ in range(count):
        p += 2
        while p == 7 or not prime(p):
            p += 2
        product *= p * p
    return product // p if needs_euler else product

def allowed(p, m):
    return p != 7 and (p != 5 or m % 3 != 0)

def check(k, limit):
    stats = Counter()
    def visit(m, sigma, prev, left, needs_euler):
        if m * lower_size(prev, left, needs_euler) > limit or sigma >= 2 * m:
            return
        stats[left] += 1
        if left == 1:
            deficiency = 2 * m - sigma
            simple, rem = divmod(sigma - EXCESS, deficiency)
            possible = {simple} if not rem and needs_euler else set()
            if sigma > EXCESS:
                # With exponent at least two mq has negative excess.
                possible.add(sigma // deficiency + 1)
            else:
                # Initial cofactors 1,3,5 cannot give abundance with a single
                # remaining prime under our 7- and 15-divisibility conditions.
                assert m in (1,3,5)
                assert sigma * 3 <= 2 * m * (3-1)
            for q in possible:
                if q <= prev or q % 2 == 0 or not allowed(q, m) or gcd(q, m * sigma) > 1:
                    continue
                power = q if needs_euler else q*q
                if needs_euler and q % 4 != 1:
                    continue
                step = q**(4 if needs_euler else 2)
                while m * power <= limit:
                    block_sum = (q * power - 1) // (q - 1)
                    if sigma * block_sum == 2 * m * power + EXCESS:
                        # Keep composite-base false positives for a separate primality check.
                        raise RuntimeError(('verify candidate', m, q, power, m * power))
                    power *= step
            return
        p = prev + 2
        while m * p**(2 * left - int(needs_euler)) <= limit and sigma * p**left > 2 * m * (p - 1)**left:
            if allowed(p, m) and prime(p) and sigma % p:
                for euler in (False, True):
                    if euler and (not needs_euler or p % 4 != 1 or gcd(p+1,m) > 1):
                        continue
                    need = needs_euler and not euler
                    minimum = lower_size(p, left-1, need)
                    power = p if euler else p*p
                    step = p**(4 if euler else 2)
                    while m * power * minimum <= limit:
                        block_sum = (power*p - 1) // (p-1)
                        if gcd(m, block_sum) == 1:
                            visit(m*power, sigma*block_sum, p, left-1, need)
                        power *= step
            p += 2
    visit(1, 1, 1, k, True)
    return stats

if __name__ == '__main__':
    par = ArgumentParser(description=__doc__)
    par.add_argument('decimal_exponent',type=int)
    par.add_argument('--min-k',type=int,default=1)
    par.add_argument('--max-k',type=int)
    args = par.parse_args()
    assert __debug__ and args.decimal_exponent >= 1 and 1 <= args.min_k
    limit = 10**args.decimal_exponent
    k = args.min_k
    total = 0
    while lower_size(1,k,True) <= limit and (args.max_k is None or k <= args.max_k):
        stats = check(k, limit)
        total += stats[1]
        print('k', k, 'terminal prefixes',stats[1], 'total prefixes',sum(stats.values()),flush=True)
        k += 1
    print('completed; terminal prefixes',total,'next k',k,'smallest possible size',lower_size(1,k,True),flush=True)
