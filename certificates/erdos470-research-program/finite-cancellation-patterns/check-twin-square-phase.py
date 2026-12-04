"""Exact checks for the square-cofactor branch at two twin singletons."""
from fractions import Fraction as Q
from math import gcd, isqrt, prod


def primes_to(limit):
    marks = bytearray(b"\1") * (limit + 1)
    for p in range(2, isqrt(limit) + 1):
        if marks[p]:
            marks[p * p::p] = b"\0" * ((limit - p * p) // p + 1)
    return [p for p in range(2, limit + 1) if marks[p]]


def beta_power(exponent, modulus):
    """Return the coefficients of (5+2 sqrt(6))^exponent modulo modulus."""
    a, b, c, d = 1, 0, 5, 2
    while exponent:
        if exponent % 2:
            a, b = (a*c + 6*b*d) % modulus, (a*d + b*c) % modulus
        c, d = (c*c + 6*d*d) % modulus, 2*c*d % modulus
        exponent //= 2
    return a, b


def pell(index, modulus):
    a, b = beta_power((index - 1) // 2, modulus)
    return (a + 2*b) % modulus, (a + 3*b) % modulus


def sigma_target(z):
    return 3*z*z - 2*z - 2


def log_interval(x):
    """Enclose ln x with finite rational atanh bounds, for 1 <= x <= 2."""
    assert 1 <= x <= 2
    t = (x - 1) / (x + 1)
    n = 14
    low = 2 * sum(t**(2*k + 1) / (2*k + 1) for k in range(n))
    error = 2 * t**(2*n + 1) / ((2*n + 1) * (1 - t*t))
    return low, low + error


log2_low, log2_high = log_interval(Q(2))


def log_prime(p):
    k = p.bit_length() - 1
    low, high = log_interval(Q(p, 2**k))
    return k*log2_low + low, k*log2_high + high


primes = primes_to(100000)
split = [p for p in primes if p % 12 in (1, 11)]
product = prod(split[:795])
first_794 = Q(prod(split[:794]), prod(p - 1 for p in split[:794]))
first_795 = Q(product, prod(p - 1 for p in split[:795]))
bootstrap = prod(split[:4])
assert split[:4] == [11, 13, 23, 37]
assert Q(299, 240) < Q(19, 11)
assert bootstrap == 121693
assert first_794 < 2 - Q(3, bootstrap) < 2 < first_795
assert split[793:795] == [13499, 13513]
assert 10**2895 <= product < 10**2896
assert 10**11583 <= 4*product**4 < 10**11584
print("Split primes 794,795:", *split[793:795],
      "| floor(10^15 I):", *(int(v*10**15) for v in (first_794, first_795)))
print("Exact ranks and decimal digits: omega(y) >= 795; omega(N) >= 797;"
      " y >= a 2896-digit integer; N >= an 11584-digit integer.")

for j in range(1, 33, 2):
    z5, _ = pell(j, 5)
    z7, _ = pell(j, 7)
    assert ((3*z5 - 2) % 5 == 0) == (j % 8 in (3, 5))
    assert ((3*z7 - 4) % 7 == 0) == (j % 16 in (7, 9))
    assert (sigma_target(z7) % 7 == 0) == (j % 16 in (5, 11))
assert beta_power(4, 5) == (1, 0) and beta_power(8, 7) == (1, 0)
assert pell(7, 13) == (10, 0)
assert not any(sigma_target(z) % 61 == 0 for z in range(61))
assert not any(sigma_target(z) % 19 == (3*z*z - 2*y*y - 1) % 19 == 0
               for z in range(19) for y in range(19))

edges = [(3, 11, 7), (5, 109, 7), (11, 23, 7), (13, 1117, 7),
         (17, 373, 7), (23, 47, 61), (47, 1223, 19)]
for t, r, absent in edges:
    assert t in primes and r in primes
    _, value = pell(t, r*r)
    assert value % r == 0 and value != 0
    assert (r*r + r + 1) % absent == 0
print("Certified forcing edges (index, input, excluded output):", edges)

def upper_log_support(bases, improve_at_five=False):
    m = min(bases)
    z = prod(Q(p, p - 1) for p in bases)
    w = sum(log_prime(p)[1] / (p - 1) for p in bases)
    upper = Q(m, m - 1) * (z*w + (z - 1)*(1 - log2_low))
    if improve_at_five:
        assert m == 5
        upper -= (log_prime(5)[0] + 1 - log2_high) / 4
        upper += log_interval(Q(109, 108))[1]
    return upper


lower_log = log_interval(2 - Q(3, bootstrap))[0]
for bases, refine, cap in [((17, 19, 23), False, 659),
                           ((13, 17, 1117), False, 547),
                           ((5, 19, 109), True, 672)]:
    upper = upper_log_support(bases, refine)
    assert upper < Q(cap, 1000) < lower_log
    print("Upper bound on 1000 log I at", bases, "<", cap)

# One modest support sieve. Each saturation update is rounded upwards.
scale = 10**18
hi = scale
count = 0
for r in split:
    chi6 = 1 if r % 8 in (1, 7) else -1  # (3/r)=1 already
    odd_order = r - chi6
    for divisor in (2, 7):
        while odd_order % divisor == 0:
            odd_order //= divisor
    if beta_power(odd_order, r) == (1, 0):
        hi = (hi*r + r - 2) // (r - 1)
        count += 1
assert Q(hi, scale) < Q(180, 100)
# Above 100000, m extra factors can increase saturation by at most
# (1-1/100000)^(-m) <= 1/(1-m/100000) for m<100000, by Bernoulli.
extra = int(100000 * (1 - Q(hi, scale) / (2 - Q(3, bootstrap))))
assert Q(hi, scale) / (1 - Q(extra, 100000)) <= 2 - Q(3, bootstrap)
print("Orders coprime to 14 through 100000:", count, "; saturation <=",
      hi, "/10^18; hence at least", count + extra + 1, "input prime bases.")
