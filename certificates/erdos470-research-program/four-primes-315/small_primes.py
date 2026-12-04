"""Exact checks at the fixed cores in the seven-prime consequence."""
from math import isqrt,prod


def divisors(n):
    return sorted({v for i in range(1,isqrt(n)+1) if n%i==0 for v in (i,n//i)})


def sums(weights):
    b=1
    for d in weights:
        b|=b<<d
    return b


def g(n):
    ds=divisors(n)[:-1]
    s=sum(ds)
    return sums(ds)==((1<<(s+1))-1)^(1<<2)^(1<<(s-2))


def run():
    for n in (315,315*307,1155,1365):
        assert g(n)
    for n in (945,1575,2205,5775,8085,6825,9555,12705):
        assert (sums(divisors(n)[:-1])>>n)&1
    for core,p in ((315,307),(105,13)):
        ds=divisors(core)
        Y=sums(ds)
        S=sum(ds)
        residues={i%p for i in range(S+1) if (Y>>i)&1}
        assert len(residues)==p and g(core*p)
        s=sum(divisors(core*p)[:-1])
        assert S+3*p<=s-3 and 2*p*(s-3)>=S+p*s
    pqr=(1151,1153,1163)
    assert tuple(i for i in range(1145,1164) if len(divisors(i))==2)==pqr
    assert 2304*prod(pqr)<2310*prod(i-1 for i in pqr)
    assert (sums([1,3,5,7])>>14)&1==0
    print('Two exceptional power lifts verified at (315,307), (105,13).')
    print('Eight semiperfect core divisors and the 1155 saturation bound verified.')


if __name__=='__main__':
    run()
