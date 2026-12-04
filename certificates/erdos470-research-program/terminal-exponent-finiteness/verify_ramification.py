"""Audit the n=5, q=7 terminal theorem using exact integer arithmetic."""
from math import isqrt


def sigma_trial(n):
    out = 0
    for u in range(1, isqrt(n) + 1):
        if n % u == 0:
            out += u + (n//u if u*u != n else 0)
    return out


# 5+7=12 has just the odd prime 3. Its order for 7 is one.
# 3 is the sole ramified odd prime, and z=v3(12)=1.
proof = [81, 49, 21, 7, 3, 1]
assert len(set(proof)) == 6 and sum(proof) == 2 * 3**4
assert all((3**4 * 7**3) % u == 0 for u in proof)
assert pow(7, 1, 3) == 1
# 7 is 3 mod 4, allowing the first power of 2 even without an order 2.
options = sorted(2**i * 3**j - 1 for i in range(2) for j in range(5)
                 if i+j > 0)
assert options == [1,2,5,8,17,26,53,80,161]
# An actual integer satisfying exact excess 2h with a disallowed exponent.
N = 13 * 25 * 3**5
assert sigma_trial(N) == 2*N+26
pieces = [13,9,3,1]
assert all(N % u == 0 and u < N for u in pieces)
assert len(set(pieces)) == len(pieces) and sum(pieces) == 26
print('n=5 and q=7:', options)
print('Independent divisor-sum control:', N, sigma_trial(N), sum(pieces))
