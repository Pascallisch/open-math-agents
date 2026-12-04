"""Independent complete test of squarefree abundance for specified four-prime supports."""
from fractions import Fraction
from itertools import product
from math import prod
from pathlib import Path
import json
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from fourth_audit import pool, smallprime


def exponent_representatives(primes):
    # Normalize the last nonzero digit to one, independently of the order used by the search.
    for last in range(len(primes)):
        for left in product(range(5), repeat=last):
            digits = (*left, 1, *((0,) * (len(primes) - last - 1)))
            yield prod(p**a for p, a in zip(primes, digits))


def test(primes):
    bases, partial, tail = pool(primes)
    upper = partial / (1 - tail)
    if upper < 2:
        return 'deficient', 0
    if 5 not in bases or upper * Fraction(5, 6) >= 2:
        return '5 optional', 0

    forced = [p for p in bases if p % 5 == 1 and upper * Fraction(p, p + 1) < 2]
    others = [p for p in bases if p % 5 == 1 and p not in forced]
    allowed = 0
    for a in exponent_representatives(primes):
        if pow(a, 4, 25) == 1 or any(pow(a, (p - 1)//5, p) != 1 for p in forced):
            continue
        trial = upper
        for p in others:
            if pow(a, (p - 1)//5, p) != 1:
                trial *= Fraction(p, p + 1)
                if trial < 2:
                    break
        if trial >= 2:
            allowed += 1
    return 'characters', allowed


def main():
    here = Path(__file__).resolve().parent
    large = json.loads((here/'fourth-prime-scan-1000-50000000.json').read_text())
    survivors = [row['lam'] for row in large['actual_survivors']]
    small = [p for p in range(5, 1000) if p != 7 and p != 19 and smallprime(p)]
    assert len(list(exponent_representatives((2, 3, 7, 19, 23)))) == 781
    for name, primes in (('below 1000', small), ('remaining large primes', survivors)):
        direct = 0
        for lam in primes:
            state, allowed = test((2, 3, 7, 19, lam))
            direct += state == 'deficient'
            assert state != '5 optional' and allowed == 0, (lam, state, allowed)
        print(name, len(primes), 'excluded', direct, 'by the initial index')
    state, allowed = test((2, 3, 13, 19, 29))
    assert state == '5 optional' or allowed > 0
    print('open-family control 3,13,19,29', state, allowed)


if __name__ == '__main__':
    main()
