"""Verify the concrete core and exercise the two-row argument on actual raw digit sets."""
from math import isqrt, prod
from small_primes import divisors,sums


def run():
    for h in (315,1155,1365):
        ds=divisors(h)
        S=sum(ds)
        g=(2*h-S)//2
        P=sums(ds[:-1])
        Y=sums(ds)
        assert h%g==0 and h//g>=65
        mask=(1<<(2*h+1))-1
        for q in range(11,2*h+1,2):
            if h%q==0 or len(divisors(q))!=2:
                continue
            # Subsets of the full h and q rows through 2h.
            b=Y
            for d in ds:
                if q*d<=2*h:
                    b=(b|(b<<(q*d)))&mask
            for E in range(2*g,S+1,2*g):
                if E!=h-g or q<=E:
                    assert (b>>E)&1, (h,q,E)
            menu={h-2,h+2*g+2,*range(h+2,h+2*g,2)}
            assert bool((b>>(2*h))&1)==(q not in menu)
    h=815634435
    p,q=547,1291
    assert h==1155*p*q and all(len(divisors(x))==2 for x in (p,q))
    S=2304
    assert 2*1155>S and p<=S-1155-5
    H=1155*p;S*=p+1
    assert 2*H>S and q<=S-H-5
    assert 2*h-S*(q+1)==6
    for n,f in zip((h-2,h+2,h+4,h+8),(13421,53,71,13)):
        assert 1<f<n and n%f==0
    print('All one-prime digit rows on 315, 1155, 1365 agree on the boundary and the lower targets.')
    print('Core 815634435 has deficiency six, two valid lifts, and four composite exceptions.')


if __name__=='__main__':
    run()
