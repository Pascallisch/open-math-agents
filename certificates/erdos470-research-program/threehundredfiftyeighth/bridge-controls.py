"""Exact proper-divisor certificates; standalone Python 3, no third-party packages."""
from math import isqrt, gcd


def divisors(n):
    lo = [m for m in range(1, isqrt(n)+1) if n % m == 0]
    return sorted(set(lo) | {n // m for m in lo})


def bitsets(coins):
    levels = [1]
    for coin in coins:
        levels.append(levels[-1] | (levels[-1] << coin))
    return levels


def recover(coins, levels, target):
    result = []
    assert (levels[-1] >> target) & 1
    for i in reversed(range(len(coins))):
        if not ((levels[i] >> target) & 1):
            result.append(coins[i])
            target -= coins[i]
    assert target == 0
    return sorted(result)


def check(A, h, p, c, g, delta):
    D = divisors(A)[:-1]
    s = sum(D)//h
    a = A//h
    S = a+s
    d = a-s
    assert gcd(A, sum(D)+A) % h == 0 and A % 2 and d>0
    raw = bitsets(D)[-1]
    support = [j for j in range(h*s+1) if (raw >> j)&1]
    assert max(y-x for x,y in zip(support,support[1:])) == delta
    assert divisors(p) == [1,p] and A % p and c in D
    assert p > s+1 and p<=S+1 and p*delta<=h*s-2*g+1 and p*s>=a
    assert h*(d-1)+g<=c*p<=h*(s+1)-g
    for u in range(3):
        B = A*p**u
        coins = divisors(B)[:-1]
        bit = bitsets(coins)[-1]
        total = sum(coins)
        assert total%h==0
        lattice = ((1 << (total+h))-1)//((1 << h)-1)
        center = ((1 << (total-2*g+1))-1) << g
        assert bit&lattice==lattice and bit&center==center
        print(f'A={A} p={p} c={c} height={u}: proper sum {total}; exact lattice and center')
    return D, s, a, S


D, s, a, S = check(315, 3, 107, 1, 3, 2)
assert s+1 == a-1 == 104
# The top choice for 306 must use 1, since its complement has sum 3.
assert (bitsets(D[1:])[-1] >> 306)&1 == 0
assert sum(set(D)-{3}) == 306 and 1 in set(D)-{3}
T = 107
reflected_target = 3*(T+104)
low = recover(D,bitsets(D),3*104 - T)
certificate = low + [T, 3*T]
B = 315*T
proper = set(divisors(B)[:-1])
assert set(certificate)<=proper and len(set(certificate)) == len(certificate)
assert sum(certificate) == reflected_target
assert sum(proper-set(certificate)) == 3*(T*102 + 104)
q = 109
N = B*q
E = sum(divisors(N))-2*N
assert q>s+1 and divisors(q)==[1,q] and N==3_673_845 and E==65_430
for prime in (3,5,7,107,109):
    M = N//prime
    assert sum(divisors(M))<2*M
coins = divisors(B)[:-1]
parts = recover(coins,bitsets(coins),E-B)+[B]
assert len(parts)==len(set(parts)) and sum(parts)==E
assert set(parts)<=set(divisors(N)[:-1])
print(f'N={N} is strictly primitive abundant; excess {E} represented by {parts}')

D, s, a, S = check(675, 5, 127, 3, 23, 2)
assert 127<5*(a-s-1)+23
print('Confirmed non-unit adjustment and a case requiring reflection for the chosen top row.')
