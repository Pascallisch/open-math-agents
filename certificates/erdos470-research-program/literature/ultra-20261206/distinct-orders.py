"""Exact checks for the distinct-order terminal reduction. Python standard library."""
from itertools import product
from math import isqrt, prod


def primes_of(n):
    factors = {}
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors[divisor] = factors.get(divisor, 0) + 1
            n //= divisor
        divisor = 3 if divisor == 2 else divisor + 2
    if n > 1:
        factors[n] = 1
    return factors


def geom(p, terms):
    return (p**terms - 1) // (p - 1)


def sigma(factors):
    return prod(geom(p, e + 1) for p, e in factors.items())


def chosen_orders(exponents):
    choices = [tuple(p for p in primes_of(e + 1) if p > 2) for e in exponents]
    return any(len(set(row)) == len(row) for row in product(*choices))


def divisors(n):
    small = []
    large = []
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            small.append(i)
            if i * i != n:
                large.append(n // i)
    return small + large[::-1]


def exact_from_cofactors(limit, a, b, c):
    answers = set()
    radicals = lifts = terminal_divisors = 0
    radical = 1
    while radical**6 <= limit:
        factors = primes_of(radical)
        if 2 in factors or any(e != 1 for e in factors.values()):
            radical += 1
            continue
        radicals += 1
        axes = []
        for p in factors:
            e = 2
            powers = []
            while p**e <= limit:
                powers.append((p, e))
                e += 1
            axes.append(powers)
        for row in product(*axes):
            h = prod(p**e for p, e in row)
            if h > limit:
                continue
            lifts += 1
            delta = b * h - a * sigma(dict(row))
            if delta <= 0:
                continue
            for t in divisors(delta + c):
                terminal_divisors += 1
                p, rem = divmod(b * h - t, delta)
                if rem or p <= max([2, *factors]) or p*p*h > limit or primes_of(p) != {p:1}:
                    continue
                target = (delta + c) // t
                exponent = 1
                length_sum = 1
                while length_sum < target:
                    exponent += 1
                    length_sum = p * length_sum + 1
                if length_sum != target or h*p**exponent > limit:
                    continue
                if chosen_orders([e for _, e in row] + [exponent]):
                    answers.add(h * p**exponent)
        radical += 1
    return answers, (radicals, lifts, terminal_divisors)


def literal_odd_scan(limit, a, b, c):
    divisor_sums = [0] * (limit + 1)
    for divisor in range(1, limit + 1, 2):
        for n in range(divisor, limit + 1, 2 * divisor):
            divisor_sums[n] += divisor
    return {n for n in range(3,limit+1,2)
            if a*divisor_sums[n] == b*n+c and chosen_orders(primes_of(n).values())}


def main():
    limit = 300000
    odd_height = 3**5*5**4
    odd_sum = geom(3,6)*geom(5,5)
    a_odd = pow(odd_sum, -1, odd_height)
    b_odd = (a_odd*odd_sum - 1)//odd_height
    for a,b,c,witnesses in [(1876,3475,1,{2025}), (1876,3475,3,set()),
                             (a_odd,b_odd,1,{odd_height})]:
        got, counts = exact_from_cofactors(limit, a, b, c)
        want = literal_odd_scan(limit,a,b,c)
        assert got == want
        print('synthetic', (a,b,c), 'limit',limit,'matches',sorted(got),'radicals/lifts/divisors',counts)
        assert got == witnesses

    choices = (2,4,6,8,10,12,14)
    cases = 0
    for rank in range(1,5):
        ps = (3,5,7,11)[:rank]
        rad = prod(ps[:-1])
        for heights in product(choices, repeat=rank):
            if chosen_orders(heights):
                total = prod(p**e for p,e in zip(ps,heights))
                assert rad**6 <= total
                cases += 1
    assert chosen_orders([14,14]) and not chosen_orders([2,2,4])
    print('matched height vectors',cases,'equal-height matching',(14,14))
    u = 3**4*5**2*7**2
    assert (3*5)**6 > u
    print('two distinct orders without representatives',u,'retained radical sixth power',15**6)

    fixed = {317:4,1171:1}
    fresh = dict(zip((1181,1187,1193,1201,1213,1217,1223),(18,16,12,10,6,4,2)))
    assert all(primes_of(p)=={p:1} for p in fixed)
    assert all(primes_of(p)=={p:1} for p in fresh)
    assert all(primes_of(e+1)=={e+1:1} for e in fresh.values())
    p = max(fresh)
    u = prod(q**e for q,e in fresh.items())
    q_full = prod(q**e for q,e in fixed.items())*u
    prefix = q_full//p**fresh[p]
    all_axes = fixed | fresh
    prefix_axes = {q:e for q,e in all_axes.items() if q!=p}
    residual = 104*sigma(all_axes)-105*q_full
    delta = 105*prefix-104*sigma(prefix_axes)
    assert delta>0 and residual>0 and residual!=157
    assert max(q**(2*e) for q,e in all_axes.items()) < q_full
    t = 105*prefix - delta*p
    assert (delta+residual)%t == 0 and (delta+residual)//t == geom(p,fresh[p])
    assert (105*prefix-t)//delta==p
    print('balanced 315Q arithmetic control', 'Q digits',len(str(q_full)),
          'residual digits',len(str(residual)),'prefix deficit digits',len(str(delta)),
          'terminal', (p,fresh[p]), 'actual residual modulo 1000000007',residual%1000000007)


if __name__ == '__main__':
    main()
