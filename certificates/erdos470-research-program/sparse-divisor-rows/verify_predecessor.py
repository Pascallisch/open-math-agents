"""Check the exact predecessor parametrization against a direct divisor-sum sieve."""
from math import gcd, isqrt

def solve(max_e):
    smax = max_e
    sums = [0]*(smax+1)
    for d in range(1,smax+1):
        for n in range(d,smax+1,d):
            sums[n] += d
    primes = [p for p in range(3,max_e+1,2) if sums[p]==p+1]
    out=set()
    for e in range(1,max_e+1):
        for p in primes:
            if 2*p>=e:
                break
            for k in range(2,(e-1)//p+1):
                power=1
                while (e-k)%power==0:
                    d=(e-k)//power
                    h,r=divmod(p*(e-p*k)-d,2*(p-1))
                    if not r and 0<h<=smax and h%2 and gcd(h,p)==1 and sums[h]==e-p*k:
                        assert 12*power*h < 7*e*e
                        out.add((p*power*h,p,e))
                    power *= p
    return out

def direct(limit,max_e):
    sums=[0]*(limit+1)
    for d in range(1,limit+1,2):
        for n in range(d,limit+1,2*d):
            sums[n]+=d
    primes=[p for p in range(3,limit+1,2) if sums[p]==p+1]
    out=set()
    for m in range(1,limit+1,2):
        k=sums[m]-2*m
        if k<2:
            continue
        for p in primes:
            n=p*m
            if n>limit:
                break
            e=sums[n]-2*n
            if 0<e<=max_e:
                out.add((n,p,e))
    return out

if __name__=='__main__':
    cap=1300
    bound=150000
    inputs=solve(cap)
    covered={r for r in inputs if r[0]<=bound}
    assert covered==direct(bound,cap) and covered
    threshold=isqrt((12*10**28)//7)
    assert threshold==130930734141595 and 7*threshold**2<=12*10**28<7*(threshold+1)**2
    print('odd nonprimitive positive-abundance (N,p,e) control rows, k>=2, e<=1300:',len(inputs))
    print('exactly matched direct sieve through',bound,':',len(covered))
    print('integer cutoff from the external published range:',threshold)
