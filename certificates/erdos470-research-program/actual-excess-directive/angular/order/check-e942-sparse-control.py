"""Prime proofs, target congruences and a semiperfection certificate on the same input."""
from math import gcd, isqrt, lcm, prod

blocks = [
    (317, 4), (967, 1), (991, 1), (997, 1), (1033, 1), (1051, 1), (1087, 1),
    (1951, 1), (68311, 1), (173592403, 1), (88494327859513, 1), (43202142560108113, 1),
]
certificates = {
    173592403: (3, [2, 3, 1747, 16561]),
    88494327859513: (5, [2, 2, 2, 3, 3687263660813]),
    43202142560108113: (10, [2, 2, 2, 2, 3, 7, 8753, 216523, 67843]),
}


def trial_prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


for p, _ in blocks:
    if p not in certificates:
        assert trial_prime(p)
        continue
    base, factors = certificates[p]
    assert prod(factors) == p - 1 and all(trial_prime(q) for q in set(factors))
    assert pow(base, p - 1, p) == 1
    assert all(gcd(pow(base, (p - 1) // q, p) - 1, p) == 1 for q in set(factors))
    # The displayed unit has order p-1 modulo p. A composite p has fewer than p-1 units.


def geometric(p, exponent):
    return sum(p**i for i in range(exponent + 1))


def strict_crossing(blocks, num, den):
    n = prod(p**a for p, a in blocks)
    sigma = prod(geometric(p, a) for p, a in blocks)
    assert den * sigma > num * n
    for p, a in blocks:
        cofactor_sum = sigma // geometric(p, a)
        deleted_sum = (sigma - cofactor_sum) // p
        assert den * deleted_sum < num * (n // p)
    return n, sigma


q, sigma_q = strict_crossing(blocks, num=105, den=104)
n, sigma_n = strict_crossing([(3, 2), (5, 1), (7, 1)] + blocks, num=2, den=1)
shift = 104 * sigma_q - 105 * q
excess = sigma_n - 2*n
assert n == 315*q and excess == 6*shift and shift > 157
assert gcd(q, sigma_q) == gcd(sigma_q, 105*157) == 1
assert gcd(q, 104*sigma_q-157) == 317**4
passing = [geometric(p, a) for p, a in blocks if (105*q+157) % geometric(p, a) == 0]
assert passing == [968, 998]
assert (shift - 157) % lcm(317**4, *passing) == 0
assert all(p == 317 or p > 942 for p, _ in blocks)
assert sum(d for d in range(1, 943) if n % d == 0) == 941

# Complementing these distinct proper divisors among all proper divisors represents n.
representing_excess = [
    8303844883834049261892755650078028660286444884420247454228899,
    42968905258270435743507956729470333626911653298827129969401,
    47469888364666527702048548738645711811923276097126836845,
    53888503055415066742597245296002739520628360494025131,
    247433355529417065305293780781843002524984159338145,
    43577903391212487871708086969048334725251937765,
    16959662065925130617969880288042521731148565,
    6418888200538786745107913567469477646515,
    914315637105368723759511902683301365,
    198416556230637244191582017520695,
    396138381915995559100688735565,
    141632909055567466688682027,
    177640188828379699028811,
    43327476923437167741,
    160417090629484555,
    867528901954515,
    7577911657603,
    739297573,
    6046149,
    29265,
    997,
    1,
    3,
    5,
    7,
    15,
]
assert len(set(representing_excess)) == len(representing_excess) == 26
assert all(0 < d < n and n % d == 0 for d in representing_excess)
assert sum(representing_excess) == excess
print('Relative and ordinary strict crossings verified. Q has', len(blocks), 'prime bases.')
print('The retained prime power is', 317**4, 'and the passing outputs are', passing)
print('Combined congruence modulus:', lcm(317**4, *passing))
print('Actual ordinary excess:', excess)
print('942 is missing; the actual excess is represented by 26 distinct proper divisors.')
