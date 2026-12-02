"""Exact minimum n for coprime abundant odd-exponent numbers coprime to 30."""
from math import gcd, isqrt, prod
from pathlib import Path

MINIMUM = int("440865999728235109117762705259336677421760392543454474901502055975022003226505027098709805500707")
SUPPORT = (7,11,17,19,23,29,31,47,53,59,71,73,79,89,103,107,127,149,163,179,
           191,193,199,233,239,257,269,277,311,313,331,337,359,383,389,401,
           409,421,431,443,449,457)
PRIMES = tuple(p for p in range(7,4000,2) if all(p%d for d in range(2,isqrt(p)+1)))


def exclude_below_minimum():
    visits = 0

    def visit(allowed, radical, cost, numerator, denominator):
        nonlocal visits
        visits += 1
        # The ratio here is an upper bound once an exponent >= 5 is chosen.
        assert numerator <= 2*denominator, 'unexcluded relaxed prefix'
        size, top, bottom = cost, numerator, denominator
        for q in allowed:
            size *= q
            if size >= MINIMUM:
                return
            top *= q
            bottom *= q-1
            if top > 2*bottom:
                break
        else:
            raise AssertionError('Extend the prime table.')

        q, rest = allowed[0], allowed[1:]
        sigma3 = 1+q+q*q+q**3
        choices = ((q,q+1,q,q+1), (q**3,sigma3,q**3,sigma3),
                   (q**5,q,q-1,q+1))
        for price, a, b, required in choices:
            if cost*price >= MINIMUM or gcd(required,radical) != 1:
                continue
            # Every later odd-exponent prime r has r+1 | sigma(r^e).
            # Also r cannot divide what is already known to divide sigma(q^e).
            later = tuple(r for r in rest if (r+1)%q and required%r)
            visit(later,radical*q,cost*price,numerator*a,denominator*b)
        visit(rest,radical,cost,numerator,denominator)

    visit(PRIMES,1,1,1,1)
    return visits


def positive():
    powers = [3 if p in (7,11,19) else 1 for p in SUPPORT]
    n = prod(p**a for p,a in zip(SUPPORT,powers))
    s = prod((p**(a+1)-1)//(p-1) for p,a in zip(SUPPORT,powers))
    assert all(p in PRIMES for p in SUPPORT) and len(set(SUPPORT)) == 42
    assert n == MINIMUM and gcd(n,30) == gcd(n,s) == 1 and s > 2*n
    divisors = tuple(map(int,Path(__file__).with_name("semiperfect-value.txt").read_text().split()))
    assert len(divisors) == len(set(divisors)) == 40
    assert all(0 < d < n and n%d == 0 for d in divisors)
    assert sum(divisors) == s-2*n
    return n,s


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    nodes = exclude_below_minimum()
    n,s = positive()
    print('relaxed exponent tree',nodes,'nodes, all smaller numbers excluded')
    print('minimum',n)
    print('distinct primes',len(SUPPORT),'excess',s-2*n,'coprime',gcd(n,s))
    print('semiperfect control: 40 distinct proper divisors sum to the excess')
