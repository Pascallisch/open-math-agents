from math import gcd, isqrt, prod

def prime(n):
    if n < 2:
        return False
    return all(n % k for k in range(2, isqrt(n) + 1))

blocks = [631, 967, 997, 1051, 1237, 100003]
assert all(prime(x) for x in [317, *blocks, 1013, 1033])
H = 317**4 * prod(blocks)
S = sum(317**i for i in range(5)) * prod(x + 1 for x in blocks)
A, B = 104*S, 105*H
d = B - A
assert d > 0 and gcd(H, S) == gcd(S, 105*157) == 1

def K(c):
    return d*((A*B-d*c)**2 - A*A*B*c)

factors = [13577, 30631, 37571, 488407, 464587, 327771473]
assert all(prime(x) for x in factors)
cofactor = 3635468206329132312355373856742694073318420202592747177726315431002040072561494135095307874270753061548276930027620674130593
assert K(157) == prod(factors)*cofactor
print('H, A, B, d:', H, A, B, d)
print('known factors:', factors)
print('unfactored cofactor:', cofactor)

p, r = 1013, 1033
F = d*p*p-A*p-A
shift = A*(p*p+p+1)*(r+1)-B*p*p*r
assert F > 0 and shift > 0 and shift != 157
assert F*r == A*(p*p+p+1)-shift and K(shift) % F == 0
assert gcd(S*(p*p+p+1)*(r+1), 105*157) == 1
print('planted F, shift, K(shift) mod F:', F, shift, K(shift) % F)
