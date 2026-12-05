"""Planted stationary equations at two altered rational levels, including the search boundaries."""
from fractions import Fraction
from math import gcd, prod
from close_pair import V,Y,sieve,scan
from squared_filter import cube_window, eligible

def shifted_level(powers):
    B=prod(p**e for p,e in powers)
    sigma=prod((p**(e+1)-1)//(p-1) for p,e in powers)
    assert gcd(B,sigma)==1
    k0=B+(-pow(sigma,-1,B))%B
    x=(1+k0*sigma)//B
    assert x*B-k0*sigma==1
    return x,k0

def replay():
    d=Fraction(818,V**3)
    gmin=(1-d)*Fraction(Y,Y-1)**2
    midpoint_error=2*d*gmin/(gmin-1)**2
    square_width=(2*Y-1)*d*gmin/(gmin-1)**2
    assert midpoint_error<Fraction(1,5000)
    assert Fraction(2000**2,V)+midpoint_error<Fraction(1,2)
    assert 3271<square_width<3272
    print('Certified midpoint up to gap 4000; at most one allowed half-gap in [817,2000].')
    flags=sieve(Y)
    palette=[p for p in range(V+1,Y+1) if flags[p]]
    for k,h,side in [(410,1,'below'),(818,1000,'above')]:
        old=palette[-(k-2):] if side=='below' else palette[:k-2]
        pool=palette[:1000] if side=='below' else palette[-1000:]
        for p in pool:
            q=p+2*h
            if q<=Y and flags[q] and not (old[0]<=p<=old[-1] or old[0]<=q<=old[-1]):
                break
        else:raise AssertionError('Missing planted prime pair')
        short_palette=sorted(old+[p,q])
        powers=[(r,2 if i%3==0 and eligible(r) else 4) for i,r in enumerate(short_palette)]
        x,k0=shifted_level(powers)
        result=scan(short_palette,flags,1000,x,k0)
        assert [old[0],old[-1],k,p,q] in result['rows']
        rows=cube_window(short_palette,old,(p,q),k,x,k0)
        exp=dict(powers)
        assert [int(exp[p]==2),int(exp[q]==2),sum(exp[r]==2 for r in old)] in rows
        print('Recovered planted rank',k,'with run',old[0],old[-1],'and outside primes',p,q,'half-gap',h)
if __name__=='__main__':
    replay()
