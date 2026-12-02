"""Independent exact enumeration of odd exponents, grouped by the next actual prime."""
from math import gcd, isqrt

LIMIT = int('440865999728235109117762705259336677421760392543454474901502055975022003226505027098709805500707')
RADICAL_FLOOR = int('5257441112503691537227178684432787022694625633171471104947914802717409742904687')


def sieve(high):
    prime = bytearray(b'\1')*(high+1)
    for d in range(2,isqrt(high)+1):
        if prime[d]:
            prime[d*d::d] = bytes((high-d*d)//d+1)
    return tuple(p for p in range(7,high+1) if prime[p])


def replay(budget=LIMIT):
    primes = sieve(3000)
    nodes = tested_powers = 0
    best = None

    def extend(start, radical, n, s, powers):
        nonlocal nodes, tested_powers, best
        nodes += 1
        if s > 2*n:
            assert n == LIMIT and gcd(n,s)==1, (n,s,powers)
            # The first full abundant prefix has no room for a further larger prime.
            assert n*(powers[-1][0]+1)>budget
            assert best is None
            best = powers
            return
        # Test each permitted next actual prime in increasing order.
        # Bounds on all still-larger choices are checked afresh after shifting it.
        allowed = [q for q in primes[start:] if s%q and gcd(q+1,radical)==1]
        for pos,p in enumerate(allowed):
            min_cost, up, down = n,s,n
            for q in allowed[pos:]:
                min_cost *= q
                if min_cost > budget:
                    return
                up *= q
                down *= q-1
                if up > 2*down:
                    break
            else:
                raise AssertionError('Extend the sieve bound.')
            # Since every final radical is at least RADICAL_FLOOR, this
            # quotient bounds the extra factor p^(a-1) for the next prime.
            extra_cap = budget*radical//(n*RADICAL_FLOOR)
            power, sigma, extra = p,p+1,1
            while n*power <= budget and extra <= extra_cap:
                tested_powers += 1
                if gcd(sigma,radical) == 1:
                    extend(index[p]+1,radical*p,n*power,s*sigma,powers+((p,power),))
                extra *= p*p
                power *= p*p
                sigma = sigma*p*p+p+1
        raise AssertionError('Reached the end of the sieve without an upper bound.')

    index = {p:i for i,p in enumerate(primes)}
    extend(0,1,1,1,())
    assert best and len(best) == 42
    print('exact next-prime tree',nodes,'nodes and',tested_powers,'odd prime powers')
    print('unique value permitted at or below',budget)
    print('cubed primes',[p for p,power in best if power == p**3])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    import sys
    if len(sys.argv)>1 and sys.argv[1:]!=['--through-98']:
        raise SystemExit('Use --through-98 or no options.')
    replay(10**98 if len(sys.argv)>1 else LIMIT)
