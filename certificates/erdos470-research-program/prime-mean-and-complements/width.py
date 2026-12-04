"""Exact rational checks for the published prime-mean and prime-range inequalities."""
from fractions import Fraction as F

B = 271878144
A = 6*(B+1)+1


def delta(k, repeated):
    reference = k*k*B + k*(k-1)//2
    return 2 if (k-repeated-reference)%2==0 else 1


def uniform(width, jump):
    D=width+1
    n=7*B
    return D*D*n*n*(n+1)<4*B*jump*(n-D)**3


def fixed(k, width, jump):
    D=width+1
    m=k*B+F(k-1,2)
    return F(k*k//4,k)*D**2*m*(m+1)<jump*(m-D)**3


def max_width(check):
    low, high=0,100000
    assert check(low) and not check(high)
    while high-low>1:
        mid=(low+high)//2
        if check(mid):
            low=mid
        else:
            high=mid
    return low


def run():
    assert (B+2)**3<2*((B-1)**3-1)
    assert (7*(B+2))**3 < A**7
    assert F(8,7)**3<A
    assert F((2-F(2,7))**2-1,12)*(7**2-1)>4
    assert (6*(B+1)+6)*B < 6*(B+1)*(B+1)
    print('Mean reference at seven bases:',7*7*B+21)
    for jump in (1,2):
        print('Mean step',jump,'all ranks, last certified width:',max_width(lambda w:uniform(w,jump)))
        print('Mean step',jump,'seven primes, last certified width:',max_width(lambda w:fixed(7,w,jump)))
    assert [delta(7,r) for r in range(8)]==[2,1,2,1,2,1,2,1]


if __name__=='__main__':
    run()
