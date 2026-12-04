"""Check both exact inverse searches against direct divisor sums and subset sums."""

import json
from math import isqrt
from pathlib import Path

HERE = Path(__file__).resolve().parent
OMITTED = {945: (3, 27), 442365: (1, 5)}


def proper_divisors(n):
    result = set()
    for d in range(1, isqrt(n) + 1):
        if n % d == 0:
            result.update((d, n // d))
    return sorted(result - {n})


def is_weird(n):
    proper = proper_divisors(n)
    excess = sum(proper) - n
    if excess <= 0:
        return False
    represented = 1
    mask = (1 << (excess + 1)) - 1
    for d in proper:
        if d > excess:
            break
        represented = (represented | (represented << d)) & mask
    return represented & (1 << excess) == 0


def main():
    cases = (1, 3, 5, 9, 15)
    results = set()
    tested = 0
    for c in cases:
        names = (('one-255.json', 'independently-one-255.json') if c == 1
                 else (f'primary-{c}.json', f'independent-{c}.json'))
        primary, inverse = (json.loads((HERE / name).read_text()) for name in names)
        assert primary['c'] == inverse['c'] == c
        assert primary['maximum_odd_part'] == inverse['maximum_odd_part'] == 255
        assert primary['equations'] == inverse['equations'] and not primary['unresolved']
        assert len(primary['survivors']) == len(set(map(tuple, primary['survivors']))) == primary['counts']['remaining']
        actual_rows = sum(25 * (2 * c * s - 1).bit_length() ** 2 for s in range(1, 256, 2))
        assert primary['counts']['j_tested'] == inverse['counts']['exponents'] == actual_rows
        assert primary['counts']['nonpositive_or_one'] == inverse['counts']['too_small']
        tested += actual_rows
        for s, j, n in primary['equations']:
            assert n + c == s << j and (s, j) in map(tuple, primary['survivors'])
            proper = proper_divisors(n)
            assert sum(proper) == n + 2 * c
            omitted = OMITTED[n]
            assert sum(omitted) == 2 * c and set(omitted) <= set(proper)
            assert sum(set(proper) - set(omitted)) == n and not is_weird(n)
            results.add((c, s, j, n))

    # Compute all odd divisor sums directly. No factorization or inversion.
    bound = 500_000
    sigma = [0] * (bound + 1)
    for d in range(1, bound + 1, 2):
        for multiple in range(d, bound + 1, 2 * d):
            sigma[multiple] += d
    direct = set()
    for n in range(3, bound + 1, 2):
        e = sigma[n] - 2 * n
        if e <= 0 or e % 2 or e // 2 not in cases:
            continue
        c = e // 2
        output = n + c
        j = (output & -output).bit_length() - 1
        s = output >> j
        if s <= 255:
            direct.add((c, s, j, n))
    assert direct == {row for row in results if row[-1] <= bound}
    assert {n for _, _, _, n in results} == set(OMITTED)
    assert is_weird(70) and is_weird(836) and not is_weird(12)
    print('excess and odd-part pairs', len(cases) * 128, 'exponents covered', tested)
    print('odd integers in direct divisor-sum check', (bound + 1) // 2, 'maximum', bound)
    for c, s, j, n in sorted(results):
        print('E, S, j, N', 2 * c, s, j, n, 'proper divisors omitted', *OMITTED[n])
    print('subset-sum controls: weird 70 and 836; semiperfect 12, 945 and 442365')


if __name__ == '__main__':
    main()
