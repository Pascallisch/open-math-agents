"""Check the scaled target directly in a positive-gap embedding of known integers."""
from fractions import Fraction
from math import isqrt
from axis_holes import divisors,parameters,power_sum

def next_prime(n):
    k=n+1
    while any(k%d==0 for d in range(2,isqrt(k)+1)):k+=1
    return k

def check(w):
    ds=divisors(w);S=sum(ds);bits=power_sum(ds[:-1])
    p=next_prime(4*S);q=next_prime(p);h=w*q
    assert p<q<2*p and p>4*w and q>2
    Y=[k for k in range(S-w+1) if bits>>k&1]
    axis=parameters(h,p)
    assert [v//axis.scale for v in axis.starts]==[q*y for y in Y]
    assert all(z%axis.scale==0 for z in axis.starts)
    assert axis.width==Fraction(S*(q+p),p-1)<Fraction(q,2)
    semi=w in Y
    assert semi==axis.accepts(h)
    if not semi:
        near=min(max(Fraction(q*y-h),Fraction(h-q*y)-axis.width,0) for y in Y)
        assert near>Fraction(q,2)
    return (w,p,q,S>2*w,semi,sum(divisors(h))*p>2*h*(p-1),len(Y))
if __name__=='__main__':
    print('w, p, q, w abundant, w semiperfect, saturation abundant, distinct upper sums')
    for w in (9,15,70,836,945,1575,4030,5830):
        print(*check(w))
