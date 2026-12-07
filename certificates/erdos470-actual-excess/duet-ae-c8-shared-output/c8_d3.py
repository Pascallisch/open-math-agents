# AE-C8 (Claude Duet), d = 3 checks.
# (1) j even, eps = 0: x^2 + x + 1 = M^2 has no solution with x >= 1 ((2M)^2 - (2x+1)^2 = 3).
# (2) j even, eps = 1: x^2 + x + 1 = 3 M^2  <=>  2x + 1 = 3t, (2M)^2 - 3 t^2 = 1 (Pell).  List the Pell solutions with
#     2M even, x = (3t - 1)/2, and mark those with x prime and M a prime power (M = L^(j/2)).
from sympy import isprime, perfect_power
print('(1) brute check x < 10^6, x^2+x+1 a square:', [x for x in range(1, 10**6) if int((x*x+x+1)**0.5)**2 == x*x+x+1 or (int((x*x+x+1)**0.5)+1)**2 == x*x+x+1])
u, t = 2, 1; out = []
for k in range(40):
    if u % 2 == 0:
        M = u // 2; x = (3 * t - 1) // 2
        assert x * x + x + 1 == 3 * M * M
        pp = perfect_power(M); L = M if pp is False else pp[0]
        out.append((k, x if x < 10**25 else 'big', isprime(x), M if M < 10**25 else 'big', isprime(L)))
    u, t = 2 * u + 3 * t, u + 2 * t
for o in out[:12]: print('Pell step %d: x %s prime %s, M %s, root of M prime %s' % o)
print('instances with x prime and M a prime power:', [(o[0], o[1], o[3]) for o in out if o[2] and o[4]])
