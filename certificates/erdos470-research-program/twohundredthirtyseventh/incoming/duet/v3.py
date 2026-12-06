# Check: for odd prime p != 3 and b >= 1, v3(sigma(p^(2b))) = v3(2b+1) if p = 1 mod 3, and 0 if p = 2 mod 3.
# For q = 1 mod 3 and odd a, v3(sigma(q^a)) = v3(a+1) = v3(m), m = (a+1)/2.
from sympy import primerange
def v3(n):
    k = 0
    while n % 3 == 0: n //= 3; k += 1
    return k
S = lambda p, e: (p**(e+1) - 1)//(p - 1)
bad = 0; n = 0
for p in primerange(5, 3000):
    for b in range(1, 41):
        n += 1
        want = v3(2*b+1) if p % 3 == 1 else 0
        if v3(S(p, 2*b)) != want: bad += 1
    if p % 3 == 1:
        for a in range(1, 82, 2):
            n += 1
            if v3(S(p, a)) != v3((a+1)//2): bad += 1
print('cases', n, 'failures', bad)
