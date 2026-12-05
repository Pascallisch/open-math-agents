"""Independent formal-column enumeration of terminal W±2 hole polynomials."""

from collections import Counter
from itertools import combinations
from math import gcd, isqrt


def add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def constant(i):
    return (0, i)


def polynomial_value(coefficients, p):
    a, b, c = coefficients
    return (a * p + b) * p + c


def columns(d, delta, low):
    # An ordered pair (a,b) denotes a*p+b, with p=W+delta >= 673. Every
    # intercept in a comparison is smaller than 60 in absolute value.
    W = (1, -delta)
    s = add(W, constant(-d))
    S = (2, -2 * delta - d)
    holes = set()
    for f in low:
        holes.update((constant(f), sub(s, constant(f)), add(W, constant(f)), sub(S, constant(f))))
    for i in range(1, d):
        holes.add(add(s, constant(i)))

    exceptions = {(0 if t >= 0 else 1, t) for _, t in holes}
    for t in range(S[1] + 1, 0):
        exceptions.add((1, t))  # x+p>S
    for t in range(S[1] + 1):
        exceptions.add((0, t))  # x+2p<=S

    absent = set()
    for x in exceptions:
        possible = [i for i in range(3) if add(x, (i, 0)) <= S]
        digits = [i for i in possible if add(x, (i, 0)) not in holes]
        assert digits
        j = digits[0]
        candidates = {add(v, constant(j)) for v in holes}
        candidates.update(constant(i) for i in range(j))
        candidates.update(add(S, constant(i)) for i in range(j + 1, possible[-1] + 1))
        for y in candidates:
            if all((v := sub(y, constant(i))) < (0, 0) or v > S or v in holes for i in digits):
                absent.add((y[0], y[1] + x[0], x[1]))
    return absent


def universal_factor_on_progression(poly, delta, residue, modulus):
    # W ≡ residue mod modulus; quadratic value at W is divisible by these
    # common factors at all heights. Three consecutive values suffice.
    test = [polynomial_value(poly, residue + i * modulus + delta) for i in range(3)]
    return gcd(*test)


def reducible_quadratic(poly):
    a, b, c = poly
    if a == 0:
        return False
    disc = b * b - 4 * a * c
    return disc >= 0 and isqrt(disc) ** 2 == disc


def candidates(d, delta, low):
    missing = columns(d, delta, low)
    total = (2, 2 - 2 * delta - d, -2 * delta - d)
    useful = {poly for poly in missing if poly[0] > 0}
    unit = {poly for poly in useful if gcd(polynomial_value(poly, 675 + delta), 30) == 1}
    twice = {poly for poly in unit if (v := tuple(2 * x for x in poly)) > total or v in missing}
    final = sorted(poly for poly in twice if not reducible_quadratic(poly))
    assert all(universal_factor_on_progression(poly, delta, 675, 1350) == 1 for poly in final)
    return missing, useful, unit, twice, final


def simultaneous(forms, delta, low):
    full = (1 << len(forms)) - 1
    masks = {full}
    excluded_pairs = set()
    summaries = []
    for ell in (7, 11, 13):
        squares = {x * x % ell for x in range(ell)}
        forbidden_base = ell in (7, 11) or 22 in low or (delta == 2 and ell == 13)
        residues = [i for i in range(1, ell) if (not forbidden_base or (i - delta) % ell)
                    and (delta != 2 or (i - delta) % ell in squares)]
        feasible = {sum(1 << j for j, f in enumerate(forms) if polynomial_value(f, i) % ell) for i in residues}
        masks = {m & v for m in masks for v in feasible}
        pairs = {(a, b) for a, b in combinations(range(len(forms)), 2)
                 if not any((m >> a) & (m >> b) & 1 for m in feasible)}
        excluded_pairs |= pairs
        summaries.append((ell, max(m.bit_count() for m in masks), len(pairs)))
    return summaries, excluded_pairs


if __name__ == '__main__':
    for d, delta in ((1, 2), (2, -2)):
        for low in ({2, 7, 11, 22}, {2, 7, 11}):
            missing, useful, unit, twice, forms = candidates(d, delta, low)
            if 22 in low:
                assert max(z for z in missing if z[0] == 0) == ((0, 24, -5) if d == 1 else (0, 24, -2))
                assert [len(z) for z in (missing, useful, unit, twice, forms)] == ([336, 248, 75, 52, 49] if d == 1 else [254, 190, 44, 27, 27])
            print('d', d, 'low', sorted(low), 'all holes by leading coefficient', sorted(Counter(t[0] for t in missing).items()))
            print('  quadratics, 30-units, can miss both multiples, after factoring:', [len(a) for a in (useful, unit, twice, forms)])
            print('  reducible excluded:', sorted(twice - set(forms)))
            print('  doubled holes:', [z for z in forms if tuple(2 * i for i in z) in missing])
            control, pairs = simultaneous(forms, delta, low)
            print('  (prime, maximum simultaneously surviving, incompatible pairs at prime):', control, 'union of incompatible pairs', len(pairs))
