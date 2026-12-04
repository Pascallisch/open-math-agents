"""Independent bitset tests of all small windows; integer masks, no interval-merging code."""
from itertools import combinations
from math import gcd,isqrt


def divs(n):
    a=[d for d in range(1,isqrt(n)+1) if n%d==0]
    return sorted(set(a+[n//d for d in a]))


def mask(ds):
    bits=1
    for d in ds:
        bits|=bits<<d
    return bits


def primes(n):
    yes=bytearray(b'\1')*(n+1)
    for x in range(2,isqrt(n)+1):
        if yes[x]:
            yes[x*x:n+1:x]=bytes((n-x*x)//x+1)
    return [x for x in range(2,n+1) if yes[x]]


def possible(y,e,q):
    return any((y>>u)&1 and (y>>(e-q*u))&1 for u in range(e//q+1))


def main():
    early={126:([43,83,101,113],[(43,83)]),138:([61,113,131],[]),
           150:([67,73,107,137],[]),162:([61,67,79,137,149],[(61,67),(67,79)])}
    for h,initial,stable_holes in ((55,1,[2,7,22]),(65,2,[2,7,11])):
        for a in range(initial,initial+4):
            b=h*3**a
            ds=divs(b);t=sum(ds[:-1]);s=sum(ds);y=mask(ds);prop=mask(ds[:-1])
            low=[i for i in range(t//2+1) if not(prop>>i&1)]
            assert all(x%3 for x in low)
            if a>initial:
                assert low==stable_holes
            assert all(prop>>j&1 for j in range(0,t+1,3))
            f=max(low)+1
            outside=[q for q in primes(b) if gcd(q,b)==1]
            mid=0
            for e in range(t+1,b):
                if e%12!=6: continue
                survivors=[q for q in outside if q<=e and not possible(y,e,q)]
                pairs=[(q,r) for q,r in combinations(survivors,2)
                       if q+r<=e and (y>>(e-q-r))&1]
                if b==165:
                    assert (survivors,pairs)==early[e]
                else:
                    assert survivors==[q for q in outside if e-q in low]
                    assert not pairs
                mid+=1
            print('base',b,'proper_sum',t,'low_holes',low,'middle_excesses_checked',mid,flush=True)
            if a==initial+1 or (h==65 and a==2):
                high=0
                for e in range(s+1,s+t//3+2-f):
                    if e%12!=6:continue
                    assert all(possible(y,e,q) for q in outside if q<=e//3)
                    high+=1
                print('upper-window exhaustive low-prime rescue',b,high,flush=True)


if __name__=='__main__':
    main()
