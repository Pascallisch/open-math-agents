"""Independent exact checks for the small semiperfect example and the clustered control."""
from itertools import product
from math import gcd, isqrt, prod

G = 819
V = 3003**2
v = V // G
bases = (3, 7, 11, 13)
divisors = sorted(prod(t**e for t, e in zip(bases, exponents))
                  for exponents in product(range(3), repeat=4))
S = sum(divisors[:-1])
assert V == divisors[-1] and S == V-G and sum(divisors) == G*(2*v-1)


def outputs(b):
    p = 2*v*b+15
    q, remainder = divmod(p*(2*v*b-v)-15, 16)
    assert remainder == 0 and q % 2 == 1
    return p, q


def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def subset(coins, target):
    """Bound the integer bitsets by target and retain predecessor layers."""
    mask = (1 << (target+1))-1
    layers = [1]
    for coin in coins:
        layers.append((layers[-1] | layers[-1] << coin) & mask)
    assert (layers[-1] >> target) & 1
    chosen = []
    for i in reversed(range(len(coins))):
        if not (layers[i] >> target) & 1:
            chosen.append(coins[i])
            target -= coins[i]
    assert target == 0
    return chosen


p, q = outputs(1)
assert trial_prime(p) and trial_prime(q)
n = V*p*q
e = sum(divisors)*(p+1)*(q+1)-2*n
a = subset(divisors[:-1], G*(p-1)-q)
certificate = a + [q] + [p*d for d in divisors[:-1]]
assert all(0 < d < n and n % d == 0 for d in certificate)
assert len(certificate) == len(set(certificate)) and sum(certificate) == e == p*V-G
print("B=1:", n, "excess", e, "p", p, "q", q)
print("Certificate uses q, all p times proper divisors of V, and", sorted(a))

primes = [9028609,9513071,9557113,9953491,10217743,10746247,10834331,
          10966457,11010499,11494961,12067507,12596011,3957834329]
assert len(set(primes)) == 13 and all(trial_prime(t) and t > V for t in primes)
b = prod(t*t for t in primes)
sigma_b = prod(t*t+t+1 for t in primes)
error = b-22021*(sigma_b-b)-1
p, q = outputs(b)
assert error > 0 and error % 44042 == 0 and q > p*V
assert gcd(p*q, V*b) == 1 and gcd(p,q) == 1
e = sum(divisors)*sigma_b*(p+1)*(q+1)-2*V*b*p*q
assert e == p*V-G-G*error*(p+1)*(q+1) < 0
assert [len(str(x)) for x in (p,q)] == [193,384]
print("Thirteen-base square: terminal digits 193 and 384, error divisible by 44042, actual excess negative.")
print("Terminal primality is independently validated with the supplied PARI certificates.")
