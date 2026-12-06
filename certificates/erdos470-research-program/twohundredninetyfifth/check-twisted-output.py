"""Direct power-image and complete reduced-class replays of the quadratic twist."""
from math import lcm,gcd,prod
from sympy import factorint,kronecker_symbol,primerange,divisors
def sf(e):return prod(p for p,k in factorint(e).items() if k%2)
def conductor(u):
    x=sf(abs(u))*(1 if u>0 else -1)
    return abs(x if x%4==1 else 4*x)
def val2(n):return (n&-n).bit_length()-1
def zero(d,g):
    if d%2:return d%conductor(-g)==0
    j=val2(d)
    return j in (1,2) and d%conductor(g if j==1 else -2*g)==0
rules=cases=0
for d in range(2,41):
    for g in (1,2,3,4,5,6,7,10,11,12,15,18,21,26):
        M=lcm(2*d,conductor(-g))
        us=[r for r in range(1,M,d) if gcd(r,M)==1]
        misses=sum(kronecker_symbol(-sf(g),r)!=(-1)**((r-1)//d) for r in us)
        assert (misses==0 if zero(d,g) else 2*misses==len(us)),(d,g,M,us,misses,zero(d,g))
        rules+=1
for p in primerange(3,180):
    for e in (1,2,3,7,9,18):
      for K in (1,3,5,15):
        if (e*K)%p==0:continue
        powers={K*x*x%p for x in range(1,p)}
        for L in (4,6,8,12,20,24):
          P={q for q in range(2,p) if pow(q,L,p)==1 and (-e*q)%p not in powers}
          S=set()
          for d in divisors(gcd(L,p-1))[1:]:
            if kronecker_symbol(-e*K,p)==(-1)**((p-1)//d):continue
            S.update(q for q in range(2,p) if pow(q,d,p)==1 and all(pow(q,d//r,p)!=1 for r in factorint(d)))
          assert P==S
          cases+=1
for e in range(1,501):
    assert zero(2,e)==(sf(e)==1)
    assert zero(4,e)==(sf(e)==2)
    assert (sf(e)-sf(2*e))%2
print(f'{rules} reduced progression tests and {cases} direct twisted power-image comparisons')
print('500 excess classes: d=2, d=4 and the opposite-parity kernel exceptions checked')
for E in range(1,150,2):
    assert val2(conductor(-2*E))==3
    for d in range(3,50,2):assert not zero(d,2*E)
print('1800 odd-excess/order cases checked for the uniform 2-part exclusion')
