"""Exact arithmetic for three deficiency-three singleton profiles."""
from math import isqrt
from escaped_lattice_controls import divisors


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def check(a, p, q):
    S = 2*a - 3
    assert prime(p) and prime(q) and a+2 <= p < q < S
    assert S*(p+1)*(q+1) - 2*a*p*q == a-1
    U = (2*a*p*q+a-2)//(a-1)
    assert U < 8*a*a
    return S, U


S, U = check(35, 43, 47)
assert 43-2*5 == 25+7+1
assert all(175 % t == 0 and t < 175 for t in (25, 7, 1))
print("square-kernel physical repair:", 35, 43, 47, 5, [25,7,1])

S, U = check(3823, 4987, 5209)
ell = 4873051
assert prime(3823) and prime(ell)
assert 3823**4 > U >= 3823**2+3823+1 == 3*ell
assert ell > isqrt(U) and S % ell
print("forced square output:", 3823, S, U, isqrt(U), ell)

S, U = check(575, 757, 773)
assert 575 == 5**2*23 and 3**14 > U and 5**10 > U
assert (3**11-1)//2 == 23*3851 and prime(3851)
assert 3851 > isqrt(U) and S % 3851
suppliers = []
for r in range(3, isqrt(U)+1, 2):
    if not prime(r):
        continue
    for j in range(2, 14, 2):
        val = (r**(j+1)-1)//(r-1)
        if val > U:
            break
        if val % 23 == 0:
            suppliers.append((r,j))
assert suppliers == [(3,10)]
print("forced 23 supplier:", S, U, isqrt(U), suppliers, 3851)
