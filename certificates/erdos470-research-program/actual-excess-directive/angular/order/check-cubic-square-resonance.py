from math import gcd, isqrt

def prime(n):
    return n >= 2 and (n == 2 or (n % 2 and all(n % i for i in range(3, isqrt(n) + 1, 2))))

def geometric(p, exponent):
    return (p**(exponent + 1) - 1) // (p - 1)

for p in (29, 107, 1019, 10061, 100343, 1000253):
    A = 3*p - 4
    B = A + 3
    q = 3*p*p - 4*p - 8
    assert prime(p) and prime(q) and gcd(p*q, B) == gcd(A, B) == 1
    def shift(i, j):
        return A*geometric(p,i)*geometric(q,j) - B*p**i*q**j
    C = shift(3,2)
    J = A*p*q - B*(p-1)*(q-1)
    assert 3*p - B == 1 and J == 9
    assert 0 < C == 72*p**3 - p*p - 297*p - 228 < 72*p**3
    assert max(shift(2,2),shift(3,1)) < 0
    if p == 29:
        assert (q,A,B,C) == (2399,83,86,1746326)
    print(p, q, C, 'prime bases and both strict deletions verified')
