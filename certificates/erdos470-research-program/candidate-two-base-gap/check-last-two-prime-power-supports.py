"""Finite denominator/power comparisons remaining at p=3 and p=5."""
from fractions import Fraction as F
from itertools import combinations
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n) + 1))


def divisors_from_blocks(blocks):
    ds = [1]
    for r, e in blocks:
        ds = [d * r ** j for d in ds for j in range(e + 1)]
    return ds


def index(r, e):
    return F(r ** (e + 1) - 1, r ** e * (r - 1))


def bounded_axis(base_index, r):
    if base_index * index(r, 1) >= 2:
        return F(1)  # This axis has no deficient positive exponent.
    cap = base_index * F(r, r - 1)
    assert cap != 2
    if cap < 2:
        return cap
    value = base_index
    next_exponent = 1
    while base_index * index(r, next_exponent) < 2:
        value = base_index * index(r, next_exponent)
        next_exponent += 1
    return value


def rank_two_index_cap(p, q, blocks):
    bottom = prod(index(r, e) for r, e in blocks)
    limit = bottom * F(p, p - 1) * F(q, q - 1)
    assert limit != 2
    if limit < 2:
        return limit
    split = 1
    while bottom * index(p, split) * index(q, split) < 2:
        split += 1
    caps = [F(1)]
    for i in range(1, split):
        caps.extend((bounded_axis(bottom * index(p, i), q),
                     bounded_axis(bottom * index(q, i), p)))
    return max(caps)


def check_support(p, q, blocks, known_k_bound=None):
    # If f_k>2 then I(L)>2-1/k, so k < 1/(2-cap).
    upper = rank_two_index_cap(p, q, blocks) if known_k_bound is None else F(2) - F(1, known_k_bound)
    assert upper < 2
    cap = int(1 / (2 - upper))
    complete_blocks = [r ** e for r, e in blocks]
    small_divs = divisors_from_blocks(blocks)
    actual_k = checked = 0
    pa = p
    while pa * q <= cap:
        qb = q
        while pa * qb <= cap:
            k = pa * qb
            qb *= q
            if q > pa * p or max(complete_blocks) > k:
                continue
            # All nontrivial outside primes are at most k/p after the r-row test.
            if any(r > k // p for r, _ in blocks if r > p):
                continue
            if p == 3 and sum(3 < d <= k for d in small_divs) > 2:
                continue
            actual_k = max(actual_k, k)
            p_powers = [1]
            q_powers = [1]
            while p_powers[-1] * p <= k:
                p_powers.append(p_powers[-1] * p)
            while q_powers[-1] * q <= k:
                q_powers.append(q_powers[-1] * q)
            for i, pp in enumerate(p_powers):
                if pp < pa:
                    continue
                for j, qq in enumerate(q_powers):
                    if qq < k // pa:
                        continue
                    l = pp * qq * max(small_divs)
                    sigma = sum(small_divs) * sum(p_powers[:i + 1]) * sum(q_powers[:j + 1])
                    if sigma >= 2 * l:
                        continue
                    checked += 1
                    value = l // k + sum(l // (d * u * v)
                                         for d in small_divs for u in p_powers[:i + 1]
                                         for v in q_powers[:j + 1] if d * u * v <= k)
                    assert value <= 2 * l, (p, q, blocks, k, l, value)
        pa *= p
    return cap, actual_k, checked


def report(label, rows):
    print(label, 'supports', len(rows), 'largest upper bound', max(x[0] for x in rows),
          'largest inspected k', max(x[1] for x in rows),
          'deficient exponent profiles', sum(x[2] for x in rows))


small_primes = [n for n in range(5, 74, 2) if prime(n)]
one_three = [check_support(3, q, [(r, e)])
             for q in small_primes if q <= 31 for r in small_primes if r <= 31 and r != q
             for e in (1, 2)]
report('3 with one outside prime', one_three)
two_three = []
for r, s in combinations(small_primes, 2):
    if r >= 53:
        continue
    # q divides k/3 and rs>k; r,s and q are distinct.
    for q in range(5, r * s // 3 + 1, 2):
        if q not in (r, s) and prime(q):
            two_three.append(check_support(3, q, [(r, 1), (s, 1)], r * s))
report('3 with two outside primes', two_three)
one_five = [check_support(5, q, [(3, 1), (r, e)])
            for q in small_primes if q > 5 for r in small_primes if r > 5 and r != q
            for e in (1, 2)]
report('5 with one outside prime', one_five)
