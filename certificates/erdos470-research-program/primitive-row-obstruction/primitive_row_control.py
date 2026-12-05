"""Generate examples testing two-row coverage. This is a targeted sample."""

from argparse import ArgumentParser
from math import isqrt
from sympy import nextprime


def divisors(n):
    return sorted({value for d in range(1, isqrt(n) + 1) if n % d == 0
                   for value in (d, n // d)})


def represents(coins, target):
    bits = 1
    mask = (1 << (target + 1)) - 1
    for coin in coins:
        if coin <= target:
            bits |= (bits << coin) & mask
    return bool((bits >> target) & 1)


def search(bound):
    sigma = [0] * (bound + 1)
    for d in range(1, bound + 1, 2):
        for h in range(d, bound + 1, 2 * d):
            sigma[h] += d
    found = 0
    for h in range(1, bound + 1, 2):
        s = sigma[h]
        if s >= 2 * h:
            continue
        for q in (3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
            slope = q * s - 2 * h * (q - 1)
            if h % q == 0 or slope <= 0:
                continue
            b, power = 2, q * q
            while slope * power < s:
                core = h * power
                total = s * ((q * power - 1) // (q - 1))
                deficiency = 2 * core - total
                lower = max(q, total // (deficiency + 1))
                upper = (total - 1) // deficiency
                if lower < upper:
                    # Sample only the first prime above the lower endpoint.
                    terminal = int(nextprime(lower))
                    if terminal <= upper and h % terminal:
                        excess = total - terminal * deficiency
                        assert 0 < excess < terminal
                        if excess < 100_000:
                            coins = divisors(h)
                            if not represents(coins + [q * d for d in coins], excess):
                                full = [d * q**a for d in coins for a in range(b + 1)]
                                semiperfect = represents(full, excess)
                                print('h q b R E N semiperfect:', h, q, b, terminal,
                                      excess, core * terminal, semiperfect, flush=True)
                                if not semiperfect:
                                    raise SystemExit('Candidate requires independent verification.')
                                found += 1
                                if found >= 4:
                                    return
                b += 1
                power *= q


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('bound', type=int)
    search(parser.parse_args().bound)
