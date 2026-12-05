"""Independent integer/polynomial check of Team Nonexistence's prime-kernel control."""
from collections import Counter
from math import gcd,isqrt,prod

kernel=131071
primes=[41,53,131,179,599,701,773,1019,1031,1097,1193,1559,2789,3251,3449,3671,3803,3833,4583,5003,5039,6047,6869,7247,7823]
powers={kernel:1,3:4,5:6,**{p:2 for p in primes}}
def factor(n):
    out=Counter();d=2
    while d*d<=n:
        while n%d==0:
            out[d]+=1;n//=d
        d=3 if d==2 else d+2
    if n>1:out[n]+=1
    return out
def sigma(powers):
    return prod(sum(p**j for j in range(e+1)) for p,e in powers.items())
def polynomial_product(f,g,p):
    a=[0]*5
    for i,u in enumerate(f):
        for j,v in enumerate(g):a[i+j]+=u*v
    # X^3 = -31X-21
    for k in [4,3]:
        a[k-2]-=31*a[k]
        a[k-3]-=21*a[k]
    return tuple(v%p for v in a[:3])
def frobenius(p):
    x=(0,1,0);out=(1,0,0);e=p
    while e:
        if e%2:out=polynomial_product(out,x,p)
        e//=2;x=polynomial_product(x,x,p)
    return out
def main():
    assert 4*31**3+27*21**2==kernel
    assert all(factor(p)=={p:1} for p in powers)
    n=prod(p**e for p,e in powers.items());S=sigma(powers);dels=[]
    for p,e in powers.items():
        small=powers.copy();small[p]-=1
        dels.append(2*(n//p)-sigma(small))
    assert S>2*n and min(dels)>0 and gcd(n,S)==1
    assert 2*(n+1)%(2*(kernel+1))==kernel+1
    assert (S-2*(n+1))%(2*(kernel+1))==0
    F=Counter()
    for p,e in powers.items():F.update(factor(sum(p**i for i in range(e+1))))
    F[2]-=3
    assert prod(p**e for p,e in F.items())*8==S
    odd=sorted(p for p in F if p!=2)
    assert all(pow(-kernel,(p-1)//2,p)==1 and frobenius(p)==(0,1,0) for p in odd)
    assert kernel%8==7 and F[2]%3 and all((x**3+31*x+21)%2 for x in (0,1))
    print('N =',n);print('sigma(N)-2N =',S-2*n);print('minimum proper-prime-deletion deficiency =',min(dels))
    print('input primes, odd output primes, dyadic valuation of sigma/8 =',len(powers),len(odd),F[2])
    print('odd output primes =',odd)
if __name__=='__main__':main()
