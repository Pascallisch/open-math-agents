"""Exact saturations and size bounds for the dominant even block at excess eight."""
from math import isqrt, prod

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def digits(n):
    lower = (n.bit_length() - 1) * 30103 // 100000
    while n < 10**lower:
        lower -= 1
    while n >= 10**(lower + 1):
        lower += 1
    return lower + 1

def products(primes):
    return prod(primes), prod(x - 1 for x in primes)

eligible = [r for r in range(11, 24852, 2) if r % 5 in (1, 4) and prime(r)]
assert len(eligible) == 1370 and eligible[-1] == 24851
a, b = products(eligible[:4])
assert 461*a < 882*b
p_floor = prod(eligible[:4])
assert p_floor == 187891
a, b = products(eligible[:-1])
assert a*p_floor < 2*(p_floor-1)*b
assert a*eligible[-1] > 2*b*(eligible[-1]-1)
min_h = a*a*eligible[-1]
min_p = isqrt(min_h)+1
print('First four eligible primes:', eligible[:4], ' product:', p_floor)
print('At rank 1369, saturated index < 2 - 2/187891. At rank 1370 it exceeds two.')
print('Distinct H bases >=', len(eligible), ' largest >=', eligible[-1])
print('Required non-Fermat prime factors of p-2 counted with multiplicity >=', len(eligible)//2)
print('Minimum decimal digits for H, p, and p^2 H:', digits(min_h), digits(min_p), digits(min_h**2))
