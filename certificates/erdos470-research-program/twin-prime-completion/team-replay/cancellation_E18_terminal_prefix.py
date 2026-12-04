"""Test one arbitrary exterior prime after bounded omissions from each 77-menu prefix."""
import argparse
from collections import Counter
from fractions import Fraction
from itertools import combinations
import json
from math import comb, isqrt, prod
from pathlib import Path


SCALE = 10**40
B = 3**6 * 13 * 1471**4 * 8125931461**2
S = 1093 * 14 * ((1471**5 - 1) // 1470) * (8125931461**2 + 8125931461 + 1)
MAGNITUDES = (6, 12, 18, 24)
LIST = Path(__file__).with_name('cancellation-E18-thirteen-six-blocks.jsonl')


def ceiling(n, d):
    return -(-n // d)


def terminal_pair(w, sigma):
    """The unique possible odd base and exponent giving a shift in [-24,24]."""
    deficiency = 2*w - sigma
    assert deficiency >= 96
    q = (2*w - 1) // deficiency
    if q % 2 == 0:
        q -= 1
    if q <= 2000:
        return None
    residual = 2*w - deficiency*q
    amount, e = residual, 1
    while amount < deficiency - 24:
        amount = q*amount + residual
        e += 1
    d = amount - deficiency
    return (q, e, d) if abs(d) <= 24 else None


def exact_controls():
    # An actual divisor sum with a new prime and a nonzero small excess.
    w = 2**8 * 677
    sigma = (2**9 - 1) * 678
    assert all(p % k for p in (677, 2087, 4111) for k in range(2, isqrt(p)+1))
    assert terminal_pair(w, sigma) == (2087, 1, 16)
    assert sigma*(2087 + 1) - 2*w*2087 == 16
    # This odd example reaches the actual +18 target on different prime inputs.
    w = 3**2 * 5 * 11 * 31 * 41
    sigma = 13 * 6 * 12 * 32 * 42
    assert (w, sigma, 2*w - sigma) == (629145, 1257984, 306)
    assert terminal_pair(w, sigma) == (4111, 1, 18)
    assert sigma*(4111 + 1) - 2*w*4111 == 18 == 1+3+5+9
    # Exercise higher exponents and every signed target at exact integer endpoints.
    q = 2017
    for e in (1, 2, 3, 12, 13):
        geometric = (q**e - 1) // (q - 1)
        for d in (-24, -18, -12, -6, 6, 12, 18, 24):
            residual = 128
            deficiency = residual*geometric - d
            w = (deficiency*q + residual) // 2
            sigma = 2*w - deficiency
            assert terminal_pair(w, sigma) == (q, e, d)
            assert sigma*((q**(e+1) - 1)//(q-1)) - 2*w*q**e == d
    # Plant genuine residue classes for a nonempty exterior-character projection.
    raw = [json.loads(line) for line in LIST.read_text().splitlines()]
    selected = [p for p,_ in raw]
    outputs = sorted({1093}.union(*(set(ell for ell,_ in fac) for _,fac in raw)))
    modulus = prod(outputs)
    target = 24*prod(selected)*pow(2*B, -1, modulus) % modulus
    for exponent in (1,2,3,12):
        q = pow(target, pow(exponent,-1,13), modulus)
        hits = allowed_classes(selected, outputs, q, (exponent,))
        assert (24,exponent) in hits
    return {'actual_even_control': [173312, 2087, 1, 16],
            'actual_odd_control': [629145, 4111, 1, 18],
            'algebra_controls': 40, 'exterior_character_controls': 4}


def allowed_classes(selected, witnesses, q, exponents):
    """Order-13 character tests with one base of unknown exponent."""
    radical = prod(selected)
    allowed = {(d, e) for d in MAGNITUDES for e in exponents}
    for ell in witnesses:
        if q % ell == 0:
            return set()
        h = (ell-1)//13
        assert h % 2 == 0
        # Products of old primes contribute the inverse of the radical character.
        scalar = radical * pow(2*B, -1, ell) % ell
        root = pow(q, h, ell)
        targets = {d: pow(d*scalar % ell, h, ell) for d in {d for d, _ in allowed}}
        allowed = {(d,e) for d,e in allowed if pow(root,e,ell) == targets[d]}
        if not allowed:
            break
    return allowed


def check(max_missing):
    raw = [json.loads(line) for line in LIST.read_text().splitlines()]
    primes = [p for p, _ in raw]
    assert primes == sorted(primes) and len(primes) == 77
    factors = {p: [ell for ell, _ in fac] for p,fac in raw}
    # Outward-rounded integer enclosures of actual abundancy for all exponents.
    low_pref = (S*SCALE)//B
    high_pref = ceiling(S*SCALE, B)
    numer = {p: (p**13-1)//(p-1) for p in primes}
    denom = {p: p**12 for p in primes}
    counts = Counter(too_deficient=1)  # the empty support
    exceptions = []
    near_primary = []
    for i, p in enumerate(primes):
        low_pref = low_pref*numer[p]//denom[p]
        high_pref = ceiling(high_pref*p, p-1)
        for r in range(min(max_missing,i)+1):
            for omitted in combinations(primes[:i],r):
                low, high = low_pref, high_pref
                for t in omitted:
                    low = low*denom[t]//numer[t]
                    high = ceiling(high*(t-1), t)
                if high*1000 < 1999*SCALE:
                    counts['too_deficient'] += 1
                    continue
                if low >= 2*SCALE:
                    counts['already_abundant'] += 1
                    continue
                if high >= 2*SCALE:
                    counts['straddles_two'] += 1
                    exceptions.append([p, omitted, 'straddles'])
                    continue
                theta_lo = Fraction(2*SCALE, 2*SCALE-low)
                theta_hi = Fraction(2*SCALE, 2*SCALE-high)
                # All possible final small shifts already force D0 >= 96.
                deficiency_min = max(96, B*(2*SCALE-high)//SCALE)
                error = Fraction(24,deficiency_min)
                first = max(2001, ceiling((theta_lo-1-error).numerator,
                                          (theta_lo-1-error).denominator))
                if first % 2 == 0:
                    first += 1
                last = theta_hi.numerator//theta_hi.denominator
                if not omitted:
                    near_primary.append([i+1, p, theta_lo.numerator*10**6//theta_lo.denominator,
                                         ceiling(theta_hi.numerator*10**6,theta_hi.denominator)])
                counts['near_deficient'] += 1
                selected = None
                for q in range(first,last+1,2):
                    e_one = theta_lo <= q+1+error and theta_hi >= q+1-error
                    e_large = theta_hi > q and theta_lo <= q+(1+error)/(q+1)
                    if not (e_one or e_large):
                        continue
                    counts['interval_bases'] += 1
                    if selected is None:
                        selected = set(primes[:i+1]).difference(omitted)
                        witnesses = sorted({1093}.union(*(factors[t] for t in selected)))
                    if q in selected or B % q == 0:
                        counts['overlaps'] += 1
                        continue
                    classes = set(range(13)) if e_large else {1}
                    possible = allowed_classes(selected, witnesses, q, classes)
                    if possible:
                        counts['residual_bases'] += 1
                        exceptions.append([p, omitted, q, sorted(possible)])
                    else:
                        counts['character_eliminated'] += 1
    count = sum(counts[key] for key in ('too_deficient','already_abundant',
                                        'straddles_two','near_deficient'))
    assert count == 1 + sum(comb(77,j+1) for j in range(max_missing+1))
    return dict(maximum_missing_before_largest=max_missing, supports=count, counts=dict(counts),
                prefix_theta_micro_enclosures=near_primary, unresolved=exceptions,
                controls=exact_controls())


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--missing',type=int,default=2,choices=range(5))
    print(json.dumps(check(parser.parse_args().missing),separators=(',',':')))
