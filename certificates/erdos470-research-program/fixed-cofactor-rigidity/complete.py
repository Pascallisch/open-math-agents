"""All fresh odd prime-power completions of a deficient H at 0 < e < sigma(H)."""
from argparse import ArgumentParser
from math import isqrt

def divisor_sum(n):
    return sum(x + (n // x if x * x != n else 0)
               for x in range(1, isqrt(n) + 1) if n % x == 0)

def odd_prime(n):
    return n >= 3 and n % 2 == 1 and all(n % t for t in range(3, isqrt(n)+1, 2))

def completions(h, s, e):
    d = 2*h-s
    if h < 1 or h % 2 == 0 or d <= 0 or not 0 < e < s:
        raise ValueError('Need odd deficient h and 0 < e < sigma(h).')
    solutions = []
    p, remainder = divmod(s-e, d)
    if remainder == 0 and odd_prime(p) and h % p:
        solutions.append((p, 1))
    q, slope = divmod(2*h, d)
    if slope and odd_prime(q) and h % q:
        value = s + e*(q-1)
        b = 0
        while value % q == 0:
            b += 1
            value //= q
        if b >= 2 and value == slope:
            solutions.append((q, b))
    return solutions

if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('h', type=int)
    parser.add_argument('e', type=int)
    args = parser.parse_args()
    if args.h <= 0:
        parser.error('The cofactor must be positive.')
    print(completions(args.h, divisor_sum(args.h), args.e))
