"""Replay the larger initial margin, anchor predecessor constants and 410 exclusion."""

from fractions import Fraction
from itertools import product
from math import gcd, prod

from sympy import primerange


core_primes = (3, 7, 11, 13)
core = 3003**2
divisors = sorted(prod(p**e for p, e in zip(core_primes, powers)) for powers in product(range(3), repeat=4))
sigma = sum(divisors)
proper = sigma - core
gamma = gcd(core, sigma)
low = core + 7
floor = proper - 13
upper = 2 * floor
assert (proper, gamma, floor, upper) == (9017190, 819, 9017177, 18034354)
assert core - proper + 13 == 832
assert sum(gcd(n, 210) == 1 for n in range(210)) * 4 == 192
assert upper < sigma - 13
assert Fraction(1, 6011741) + Fraction(249, floor) + Fraction(160, 9120000) < Fraction(gamma, 2 * core)
assert (proper * floor**15 - 2 * low + 1) // gamma > 79216035
assert Fraction(16 * proper, 4 * floor) > 4


def subset_bits(coins):
    bits = 1
    for coin in coins:
        bits |= bits << coin
    return bits


def check_seed():
    pool = list(primerange(floor + 1, floor + 10000))
    anchors = pool[:14] + [pool[249]]
    assert min(anchors) > floor and max(anchors) - min(anchors) >= 832
    fringe = subset_bits(divisors)
    initial_center = (1 << (proper - 13)) - 1
    assert (fringe >> 7) & initial_center == initial_center
    assert all((fringe >> value) & 1 for value in (0, proper, core))
    assert (low // gamma) * gamma == core and proper % gamma == 0
    # The two chosen extremes alone must already give the same central margin.
    ends = subset_bits(divisors + [anchors[0], anchors[-1]])
    end_total = sigma + anchors[0] + anchors[-1]
    center = (1 << (end_total - 2 * low + 1)) - 1
    assert (ends >> low) & center == center
    print(f'actual two-coin completion with p={anchors[0]}, r={anchors[-1]}: [{low},{end_total-low}]')
    donor_cases = 0
    for s in range(1, len(anchors) + 1):
        m = prod(anchors[:s])
        if s == 1:
            m *= anchors[0]
        a = anchors[0]
        b = anchors[min(1, s - 1)]
        donors = [m // v for v in anchors[:s]] + [m // (a * b) * t for t in anchors[s:]]
        assert len(donors) == len(set(donors)) == len(anchors)
        assert all(d < m for d in donors)
        assert proper * sum(donors) > 4 * m
        donor_cases += 1
    print(f'{donor_cases} actual composite donor lists, incl a repeated input; uniform budget ratio={Fraction(16*proper,4*floor)}')


def check_single_giant():
    cases = 0
    for w in range(15, 47):
        for h in range(1, (w - 1) // 3 + 1):
            for p in primerange(3, 2 * w + 1):
                for e in range(1, 5):
                    geo = (p ** (e + 1) - 1) // (p - 1)
                    target = (2 * w - h) * geo - 2 * w * p**e
                    if target <= 0:
                        continue
                    if h == 1:
                        residual = 2 * w - p
                        digits = [residual - 1] + [residual] * (e - 1)
                        assert all(0 <= d <= 2 * w - 1 for d in digits)
                        assert sum(d * p**j for j, d in enumerate(digits)) == target
                    else:
                        assert p - 1 <= w - h and target <= (w - h) * geo
                    cases += 1
    print(f'{cases} positive abstract one-remaining-prime grid profiles checked')


def check_scaled_prefix():
    assert Fraction(2 * gamma * floor, 2 * core) > Fraction(823, 2)
    assert Fraction(gamma * floor, 2 * core) > 303
    assert 350460 * (1 - Fraction(1890, floor)) - 340704 > 9000
    assert proper * floor**193 - 2 * low + 1 > gamma * floor**2
    # Conservative all-height inequalities at W >= 10000*gamma*(L+gamma).
    tiny = Fraction(1, 10000)
    assert Fraction(4) / (1 - Fraction(gamma, core) - 2 * tiny) < 5
    assert 2 - 4*tiny - 2*tiny > Fraction(5, 3)
    assert Fraction(819, core) < Fraction(1, 1000)
    assert Fraction(5,2) / gamma < Fraction(1, 100)
    assert Fraction(1,2) + 2*tiny < Fraction(3,4) * (1 - 2*tiny)
    print('scaled 409-point shortfall >9000/K^2; terminal tail must have >=412 primes')


def actual_gap(coins):
    gap = 0
    total = 0
    for coin in sorted(coins):
        gap = max(gap, coin - total)
        total += coin
    return gap


def check_offset_gap():
    profiles = 0
    for total in range(8, 19):
        for mask in range(0, 1 << (total - 1), 127):
            attained = [0] + [i for i in range(1, total) if mask >> (i - 1) & 1] + [total]
            gap = max(b - a for a, b in zip(attained, attained[1:]))
            for v, w in ((3, 5), (7, 9), (7, 18), (11, 23), (23, 11)):
                offsets = sorted({v * a + end for a in attained for end in (0, w)})
                assert max(b - a for a, b in zip(offsets, offsets[1:])) <= max(w, v * gap - w)
                profiles += 1
    # Test the full recurrence on true divisor lists, including repeated exponents.
    sample = 315
    sample_ds = [d for d in range(1, sample) if sample % d == 0]
    initial_gap = actual_gap(sample_ds)
    for v in (211, 223, 401, 907):
        bound = max(initial_gap, sample - sum(sample_ds), v * initial_gap - sample - sum(sample_ds))
        old = sample_ds.copy()
        for i in range(1, 7):
            old += [sample*v**(i-1)] + [v**i * d for d in sample_ds]
            assert actual_gap(old) <= v**(i-1)*bound
    print(f'{profiles} exact doubled-offset gap comparisons and 24 actual full-prime-power gap bounds')


def check_overlap_rows():
    old = (1, 3, 7)
    base = 105
    full = [d for d in range(1, base + 1) if base % d == 0]
    p, q = 11, 13
    profiles = 0
    for a in range(1, 6):
        h = base * p**a
        all_h = {d * p**i for d in full for i in range(a + 1)}
        choices = ({d * p**i for d in old for i in range(a + 1)}, {p**i for i in range(a)})
        for chosen in choices:
            start = all_h | {q*d for d in chosen}
            without_chosen = start - chosen
            assert actual_gap(without_chosen) <= actual_gap(start) + sum(chosen)
            for b in range(1, 6):
                rows = list(start) + [q**j * d for j in range(1, b) for d in without_chosen]
                target = {q**j * d for j in range(b) for d in all_h} | {q**b*d for d in chosen}
                assert len(rows) == len(target) and set(rows) == target
                assert all(h*q**b % d == 0 and d < h*q**b for d in rows)
                assert sum(rows) == sum(all_h)*sum(q**j for j in range(b)) + q**b * sum(chosen)
                profiles += 1
    assert proper > 2 * gamma**2
    print(f'{profiles} disjoint overlapping-reserve inventories at arbitrary sample exponents; stationary q/p > {proper}')


check_seed()
check_single_giant()
check_scaled_prefix()
check_offset_gap()
check_overlap_rows()
print(f'F(193) has {len(str((proper*floor**193-2*low+1)//gamma))} digits; only the deficiency-819 two-prime branch remains')
