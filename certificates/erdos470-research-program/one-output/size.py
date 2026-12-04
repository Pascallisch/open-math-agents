"""Exact lower bound for the length of a one-output excess-two candidate."""
from fractions import Fraction as F
from math import isqrt


def primes_up_to(n):
    return [p for p in range(3,n+1,2) if all(p%d for d in range(3,isqrt(p)+1,2))]


def size_bound():
    x=F(1,1023)+F(320000,319999**2)+F(7114,10**6)
    head=F(5,4)*F(4,3)*F(8,7)*F(31,30)*F(127,126)
    cap=head*(1+x+x*x/(2*(1-x/3)))
    assert cap<F(1999999,1000000)
    lengths=[3]+[p for p in primes_up_to(6000) if p>50]
    bounds=[]
    for R in range(713):
        K=max(0,7115-10*R)
        length=lengths[R-1] if R else 1
        order=max(K*K,5*(length-1)*(R+3*K))
        bounds.append((order,R,K,length))
    assert len(lengths)>=712 and min(bounds)==(19580000,712,0,5501)
    assert bounds[711]==(19899660,711,5,5483)
    print('index ceiling in units of 1e-9',-((-10**9*cap.numerator)//cap.denominator))
    print('minimum decimal orders, R, K and normal length',min(bounds))
    print('minimum decimal digits of N',19580001)


if __name__=='__main__':
    size_bound()
