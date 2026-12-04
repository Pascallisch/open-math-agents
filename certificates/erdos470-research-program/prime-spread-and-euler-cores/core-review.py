"""Direct director checks of the narrow excess-30 support and its quadratic obstructions."""
from fractions import Fraction as Q
from math import isqrt, prod


def prime(n):
    return n >= 2 and all(n%k for k in range(2,isqrt(n)+1))


def euler(q):
    if q%12 != 1 or q%5 == 4 or q%13 not in {j*j%13 for j in range(1,13)}:
        return False
    return all(p%4 == 1 for p in range(3,(q+1)//2+1,2) if (q+1)%(2*p)==0 and prime(p))


def main():
    eulers=[q for q in range(5,700) if prime(q) and euler(q)]
    assert eulers[0]==313 and eulers[1]>=337
    allowed=[p for p in range(11,120) if prime(p) and p not in (13,17,29)]
    with11=[p for p in allowed if p!=19][:11]
    without11=[p for p in allowed if p!=11][:10]
    def ceiling(q,ordinary):
        return Q(13*q,9*(q-1))*prod(Q(p,p-1) for p in ordinary)
    indices=[ceiling(313,without11),ceiling(337,with11[:10]),ceiling(313,with11[:9]+[with11[10]])]
    # With fewer than one ordinary prime beyond 3 there is an even stronger immediate ceiling.
    assert Q(13*313,9*312) < 2-Q(8,9*313)
    lower=2-Q(8,9*313*11**2)
    assert max(indices)<lower<ceiling(313,with11[:10])
    assert with11[:10]==[11,23,31,37,41,43,47,53,59,61]
    assert 313%7 not in {j*j%7 for j in range(1,7)}
    assert all((p*p+p+1)%7==0 for p in (11,23))
    def index(p,e):
        return Q(p**(e+1)-1,(p-1)*p**e)
    minimum=Q(13,9)*index(313,1)*prod(index(p,4 if p in (11,23) else 2) for p in with11[:10])
    assert minimum>2
    print("First two candidate Euler primes under these filters:",eulers[:2])
    print("Three alternative strict upper envelopes:",*indices)
    print("Lower envelope for the sole surviving support:",minimum)


if __name__=="__main__":
    main()
