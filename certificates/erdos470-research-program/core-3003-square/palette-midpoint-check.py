"""Exact constants and deliberately ambiguous midpoint data at both parities."""

from fractions import Fraction as F
from math import comb, isqrt


V, Y, K = 9018009, 18034354, 22021


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n)+1))


def ambiguous(parity):
    d = F(1, K*V**2)
    for m in range(Y-2000, Y-1000):
        if m % 2 != parity:
            continue
        good = [h for h in range(1, 31) if prime(m-h) and prime(m+h)]
        for h, j in zip(good, good[1:]):
            z0 = F(m*m-h*h, 2*m-1)
            z1 = F(m*m-j*j, 2*m-1)
            # One common positive rational coefficient passes the whole defect window.
            G = (1 - d/8) / (1-1/z0)
            D0 = 1-G*(1-1/z0)
            D1 = 1-G*(1-1/z1)
            if not 0 < D0 < D1 < d:
                continue
            z = G/(G-1)
            assert (2*z).__floor__() == m
            assert all((m-t) % 2 == (m+t) % 2 == 1 for t in (h, j))
            print("planted common rational level, midpoint",m,"half-gaps",h,j,
                  "endpoint primes",m-h,m+h,m-j,m+j,
                  "D0/d",str(D0/d),"floor(1000 D1/d)",(1000*D1/d).__floor__())
            return
    raise AssertionError("ambiguous case required")


def main():
    delta = F(1, K*V**2)
    zmax = F(Y*Y, 2*Y-1)
    eps = zmax*zmax*delta/(1-zmax*delta)
    width = (2*Y-1)*eps
    eta = F(818, V**5) + F(comb(818,2), V**6) + F(1, K*V**6)
    assert delta < F(5584,10**22)
    assert eps < F(45403,10**9)
    assert width < F(1637622,1000)
    assert eta < F(1372,10**35)
    assert 2*F(V, V-1000)**3 < F(2001,1000)
    assert F(1000**2,V) < F(1,9) and eta*Y**3 < F(1,10**9)
    assert F(1000**2, V-F(1,2)) < F(111,1000)
    print("floor(10^25 delta)",(delta*10**25).__floor__())
    print("floor(10^15 epsilon)",(eps*10**15).__floor__())
    print("floor(10^9 squared-gap width)",(width*10**9).__floor__())
    print("floor(10^40 combined cubic error)",(eta*10**40).__floor__())
    for parity in (0,1):
        ambiguous(parity)


if __name__ == "__main__":
    main()
