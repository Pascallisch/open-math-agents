from fractions import Fraction
from math import gcd, isqrt


# All logarithm bounds below are fractions with outward rounding.
scale = 1 << 320


def ceil_div(a, b):
    return -(-a // b)


def log_between_one_and_two(a, b):
    assert b <= a <= 2 * b
    tlo = (a - b) * scale // (a + b)
    thi = ceil_div((a - b) * scale, a + b)
    t2lo = tlo * tlo // scale
    t2hi = ceil_div(thi * thi, scale)
    plo, phi = tlo, thi
    lower = upper = 0
    terms = 130
    for j in range(terms):
        lower += plo // (2 * j + 1)
        upper += ceil_div(phi, 2 * j + 1)
        plo = plo * t2lo // scale
        phi = ceil_div(phi * t2hi, scale)
    # For t <= 1/3 the remaining 2*atanh(t) series is below this bound.
    tail = ceil_div(3 * scale, 3 ** (2 * terms + 1))
    return Fraction(2 * lower, scale), Fraction(2 * upper + tail, scale)


log2 = log_between_one_and_two(2, 1)


def log_fraction(a, b=1):
    if a < b:
        lo, hi = log_fraction(b, a)
        return -hi, -lo
    shift = a.bit_length() - b.bit_length()
    if a < b << shift:
        shift -= 1
    lo, hi = log_between_one_and_two(a, b << shift)
    return shift * log2[0] + lo, shift * log2[1] + hi


def quotient(x, y):
    assert 0 < y[0]
    endpoints = [a / b for a in x for b in y]
    return min(endpoints), max(endpoints)


p, q, a, b, c = 317, 631, 104, 105, 157
D = (p - 1) * (q - 1)
C = c * D
A = 2177404328672056349062
B = 558520247469681799810101626958305113
H = max(A, B)
assert gcd(A, B) == 1 and H < 10 ** 36
assert C * q + (q - 1) + (p - 1) < 2 * 10 ** 10
assert 2 ** 38 * 6 * 7 < 2 * 10 ** 13
assert 200000 * H < 2 ** 200 and 6 * 6 * 10 ** 15 < 2 ** 60
assert 2 * (6 * 10 ** 15) * 60 < 10 ** 18

alpha = quotient(log_fraction(p), log_fraction(q))
beta = quotient(log_fraction(p * (q - 1) * A, q * (p - 1) * B),
                tuple(2 * z for z in log_fraction(q)))
m = 523220106764030664874
n = 467353847516083345669
k = -1346195385210567156074
assert 0 < m * alpha[0] - n and m * alpha[1] - n < Fraction(1, 10 ** 21)
assert Fraction(29, 100) < m * beta[0] - k
assert m * beta[1] - k < Fraction(30, 100)
assert Fraction(29, 100) - Fraction(10 ** 18, 10 ** 21) > Fraction(1, 5)
Mlimit = 2 * 10 ** 11 * H * m
assert Mlimit < p ** 28 and Mlimit < q ** 25
print("Certified rotation: 0 < m*alpha-n < 10^-21; 0.29 < m*beta-k < 0.30")
print("Matveev and rotation bounds: max(e,f) < 10^18, then e <= 27 and f <= 24")

solutions = []
tested = 0
for e in range(1, 28):
    for f in range(1, 25):
        tested += 1
        u, v = p ** e, q ** f
        x, y = p * u, q * v
        J = (q - 1) * A * u * (x - 1) - (p - 1) * B * v * (y - 1)
        if J == 0:
            continue
        g, remainder = divmod(C * (x - y), J)
        if remainder or g <= 0:
            continue
        T, remainder = divmod((x - 1) * g * A - c * p * (p - 1), b * (p - 1) * v)
        assert remainder == 0 and T > 0
        solutions.append((e, f, g, T))
assert solutions == [(4, 1, 2, 665824310133859544609915933)]
e, f, g, T = solutions[0]
u, v = p ** e, q ** f
sp, sq = (p * u - 1) // (p - 1), (q * v - 1) // (q - 1)
modulus = a * sp * sq
T0 = (-c * pow(b * u * v, -1, modulus)) % modulus
assert T == T0 + 1000000003982 * modulus
S, remainder = divmod(b * u * v * T + c, modulus)
assert remainder == 0
assert (a * p * sq * S - b * (p - 1) * v * T,
        a * q * sp * S - b * (q - 1) * u * T) == (g * A, g * B)
assert all(T % d for d in range(2, 943))
assert all(947 % d for d in range(2, isqrt(947) + 1))
assert T % 947 == 0 and T % (947 ** 2) != 0 and S % 948 == 676
print(f"{tested} exponent pairs; forced (e, f, g, T) = {solutions[0]}")
print(f"forced sigma(T)={S}; 947 exactly divides T; forced sigma(T) mod 948={S % 948}")
print("actual E942 equalities at this reduced ratio: 0")
