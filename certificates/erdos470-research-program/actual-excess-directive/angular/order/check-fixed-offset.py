from math import isqrt, prod

a = 1999602
numerator = (a + 23)**2 + 164
assert numerator % 81 == 0 and numerator % 243 != 0 and numerator % 121 == 0
A = numerator // 3
S = 2*A - 1
u = 3*S - 14
primes = u-a, u, u+a+46
for p in primes:
    assert p % 2 and all(p % j for j in range(3, isqrt(p)+1, 2))
e = S * prod(p+1 for p in primes) - 2*A*prod(primes)
coins = [11, 33, 99, 297, 9801]
assert e == S+3409 and 3*e-u == sum(coins) == 10241
assert u > 3*A and all(3*A % c == 0 for c in coins)
assert 294030 % (243*121) == 0 and a%294030 == 235422
print('a', a, 'reduced residue', a%294030, 'triple', *primes, '3e-u', 3*e-u)
