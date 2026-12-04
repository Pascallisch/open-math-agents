"""Construct finite-height divisor grid conductor certificates by exact subset sums."""
import json
import sys
from math import gcd


def digit_representatives(p, q, height):
    residues = [None] * p
    residues[0] = 0
    for j in range(height + 1):
        term = q**j
        new = residues.copy()
        for x in residues:
            if x is not None:
                y = x + term
                r = y % p
                if new[r] is None or y < new[r]:
                    new[r] = y
        residues = new
    return residues


def find_conductor(p, q):
    assert p > 1 and q > 1 and gcd(p, q) == 1
    limit = 64
    while True:
        mask = (1 << (limit + 1)) - 1
        bits = 1
        row = 1
        height = 0
        while row <= limit:
            term = row
            while term <= limit:
                bits = (bits | (bits << term)) & mask
                term *= p
            digits = digit_representatives(p, q, height)
            if None not in digits:
                largest_digit = max(digits)
                first = (mask ^ bits).bit_length()
                if first > 0 and p * first + largest_digit <= limit:
                    return dict(p=p, q=q, height=height, conductor=first,
                                digits=digits, checked_top=p * first + largest_digit,
                                trial_limit=limit)
            row *= q
            height += 1
        limit *= 2


def main():
    inputs = [(3, 5), (5, 3), (3, 7), (7, 3), (5, 7), (7, 5)]
    if len(sys.argv) == 3:
        inputs = [tuple(map(int, sys.argv[1:]))]
    records = [find_conductor(p, q) for p, q in inputs]
    print(json.dumps(records, indent=2))


if __name__ == '__main__':
    main()
