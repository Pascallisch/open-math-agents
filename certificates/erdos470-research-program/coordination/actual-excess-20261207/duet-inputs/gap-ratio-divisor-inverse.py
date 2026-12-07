from itertools import combinations
from math import gcd, isqrt, prod


def control(n, p, u, q, v, a, b, c, kp, kq, sigma_t):
    D = (p - 1) * (q - 1)
    C = c * D
    delta = p * q * a * sigma_t - b * D * (n // (u * v))
    g = gcd(kp, kq)
    A, B = kp // g, kq // g
    x, y = p * u, q * v
    L = p * (p - 1) * B - q * (q - 1) * A
    J = (q - 1) * A * u * (x - 1) - (p - 1) * B * v * (y - 1)
    assert delta * J == C * L and g * L == delta * (x - y)
    assert (x - 1) * g * A - c * p * (p - 1) == b * (p - 1) * n // u
    print(f"N={n} ratio={A}/{B} L={L} delta={delta} J={J} g={g}")


control(70, 5, 5, 7, 7, 1, 2, 4, 8, 6, 3)
control(75, 3, 3, 5, 25, 7, 2, 718, 551, 116, 1)

p, q, c = 317, 631, 157
C = c * (p - 1) * (q - 1)
assert C == 8 * 3 ** 2 * 5 * 7 * 79 * 157
allowed39 = {10, 16, 17, 20, 28, 32, 35, 37}
assert 1 not in allowed39
assert (514 * 17 - 2) % 39 == 0
assert (514 * q * (q - 1) - p * (p - 1)) % 17 == 0

for B, power_two, factors in [(17, 3, (283, 401)), (71, 5, (113, 1747))]:
    A = 2
    L = p * (p - 1) * B - q * (q - 1) * A
    assert L == 2 ** power_two * prod(factors)
    primes = (79, 157, *factors)
    assert all(all(z % d for d in range(2, isqrt(z) + 1)) for z in primes)
    divisors = sorted(prod(t) for j in range(5) for t in combinations(primes, j))
    assert len(divisors) == len(set(divisors)) == 16
    residue = (2 * B * pow(A, -1, 39)) % 39
    first = [d for d in divisors if d % 39 == residue and d % 39 in allowed39]
    final = [d for d in first if A * d * pow(B, -1, 5) % 5 in (1, 4)
             and A * d * pow(B, -1, 7) % 7 in (5, 6)]
    print(f"ratio=2/{B} required_N1_mod39={residue} after_mod39={first} "
          f"after_mod5_7={final}")
    if B == 17:
        assert not first
        continue
    assert final == [2448488633]
    delta = 8 * final[0]
    J, remainder = divmod(C * L, delta)
    assert J == 10080 and remainder == 0
    discriminant = (1 - 4 * q * J * pow((p - 1) * B, -1, p)) % p
    assert discriminant == 52 and pow(discriminant, (p - 1) // 2, p) == p - 1
    print(f"J={J} discriminant_mod317={discriminant} Legendre=-1")
