"""Literal divisor-row certificates. Only the Python standard library is needed."""
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % k for k in range(2, isqrt(n) + 1))


def check(a, d, groups, expected):
    s = (2*a*(a+46) + 1383)//3
    A = (s+1)//2
    u = 3*s-14
    p, z = u-a, u+a+46
    e = s*((p+1)*(u+1)*(z+1)-p*u*z)-p*u*z
    assert p < u < z and all(map(prime, (p, u, z)))
    assert e == s+3409
    rows = dict(p=p, u=u, z=z, pu=p*u, pz=p*z, uz=u*z)
    terms = [rows[row]*c for row, coeffs in groups.items() for c in coeffs]
    assert all(A*d % c == 0 and c > 0 for coeffs in groups.values() for c in coeffs)
    assert len(terms) == len(set(terms))
    V, rem = divmod(sum(terms), d)
    assert rem == 0 and (V, e-V) == expected and 0 <= e-V <= s
    print(f"a={a} d={d} terms={len(terms)} V={V} remaining={e-V} S={s}")


for a, ell, r, B in [(572, 11, 10733, 133), (662, 47, 3329, 2257)]:
    s, rem = divmod(2*a*(a+46)+1383, 3)
    assert rem == 0 and (s+1)//2 == ell*r and ell != r and prime(ell) and prime(r)
    assert B == ell**2+ell+1 and gcd(s, B) == 1
assert 133 == 7*19 and 2257 == 37*61
assert 1463 == 7*11*19 and 85063 == 11**2*19*37
check(42, 19, {'p':[1], 'z':[11]}, (5582, 752))
check(482, 19, {'u':[1], 'z':[1]}, (53750, 119784))
check(572, 133, {'p':[1], 'u':[11], 'z':[1,11]}, (127876, 111658))
check(572, 11**3*10733,
      {'p':[11,121,1331,14641,118063], 'u':[11,118063],
       'z':[1,121,10733], 'pu':[1]}, (48137, 191397))
check(662, 37, {'p':[1], 'u':[1], 'z':[1]}, (76117, 240217))
check(662, 47**3*3329,
      {'p':[47,2209,3329,103823,4879681,7353761,11082241],
       'u':[47,2209,103823,4879681], 'z':[1,2209,103823,156463,7353761],
       'pz':[1], 'uz':[1]}, (102926, 213408))
