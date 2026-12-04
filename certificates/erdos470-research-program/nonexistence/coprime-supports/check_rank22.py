"""Verify a finite inequality cover for all odd squarefree supports of rank at most 21."""
from math import gcd, isqrt, prod

cutoffs = {
    (): 11, (3,): 13, (3, 7): 19, (5,): 13, (5, 11): 13, (7,): 11,
    (5, 7): 17, (5, 7, 11): 23, (5, 7, 11, 17): 31,
    (5, 7, 11, 17, 23): 37, (5, 7, 11, 17, 23, 31): 47,
    (5, 7, 11, 17, 23, 31, 37): 47,
}
primes = [n for n in range(3, 251, 2) if all(n % i for i in range(3, isqrt(n) + 1, 2))]
seen = set()

def check(prefix):
    assert prefix not in seen
    seen.add(prefix)
    cutoff = cutoffs[prefix]
    available = [q for q in primes if q > max(prefix, default=1) and all((q + 1) % p for p in prefix)]
    assert cutoff in available
    tail = [q for q in available if q >= cutoff][:21-len(prefix)]
    assert len(prefix) + len(tail) == 21
    upper = prefix + tuple(tail)
    numerator = prod(q + 1 for q in upper)
    denominator = prod(upper)
    assert numerator < 2 * denominator
    print(prefix, cutoff, tail[-1], 2 * denominator - numerator)
    for p in available:
        if p >= cutoff:
            break
        check(prefix + (p,))

check(())
assert seen == set(cutoffs)
control = (5,7,11,17,23,31,37,47,53,71,103,107,113,127,151,157,163,173,191,193,227,233)
n, sigma = prod(control), prod(p + 1 for p in control)
assert len(control) == 22 and all(p in primes for p in control)
assert gcd(n,sigma) == 1 and sigma > 2*n and sigma*233 < 2*n*234
print('rank-22 primitive abundant control', n, sigma-2*n)
