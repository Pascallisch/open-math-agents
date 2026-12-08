"""Exact low-cost control for the director's terminal-prime interval theorem."""
from math import isqrt, prod


def divisors(n):
    small = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return small + [n // d for d in reversed(small) if d * d != n]


def subset_sums(coins):
    sums = {0}
    for coin in coins:
        sums |= {s + coin for s in sums}
    return sums


H, B, g = 35, 33, 3
A = H * B
sigma_a = sum(divisors(A))
sigma_h = sum(divisors(H))
sigma_b = sum(divisors(B))
S = sigma_h - H
D = 2 * A - sigma_a
bank = [d * e for d in divisors(H)[:-1] for e in divisors(B)]
M = sum(bank)
assert len(set(bank)) == len(bank) == 12
assert (D, S, sigma_b, M) == (6, 13, 48, 624)
attained = subset_sums(bank)
assert set(range(g, M - g + 1)) <= attained
assert sigma_a >= (D + 3) * g
assert sigma_b * ((D + 1) * S - 2 * H) >= (D + 3) * g

primes = [r for r in range(sigma_a // (D + 3) + 1, sigma_a // (D + 2) + 1)
          if len(divisors(r)) == 2 and A % r != 0]
assert primes == [257, 263, 269, 271, 277, 281, 283]
for r in primes:
    N = A * r
    E = sum(divisors(N)) - 2 * N
    assert 2 * r <= E < 3 * r and E == sigma_a - D * r
    assert r >= g and g <= E - r <= M - g and E - r in attained
    assert H * E <= D * r * S + sigma_h * (r - g)
    assert prod([3, 5, 7, 11, r]) == N
    assert all(sum(divisors(N // p)) < 2 * (N // p) for p in (3, 5, 7, 11, r))

N = 1155 * 257
subset = [257, 231, 165, 77, 21, 11]
assert len(subset) == len(set(subset)) and set(subset) <= set(divisors(N)[:-1])
assert subset[0] == 257 and set(subset[1:]) <= set(bank)
assert sum(subset) == sum(divisors(N)) - 2 * N == 762 > M
print("Twelve divisors cover [3,621]. All seven primes passed, including the E=762 witness.")
