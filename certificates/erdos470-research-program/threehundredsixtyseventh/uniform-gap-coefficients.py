"""Exact positive coefficients for the uniform third-order recovery gap."""
from itertools import combinations, product
from math import comb

# Ascending polynomial coefficients, independently of any CAS.
def add(*ps):
    n=max(map(len,ps))
    return tuple(sum(p[i] for p in ps if i<len(p)) for i in range(n))

def mul(p,q):
    out=[0]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q):out[i+j]+=x*y
    return tuple(out)

def times(c,p):
    return tuple(c*x for x in p)

def power(p,n):
    out=(1,)
    for _ in range(n):out=mul(out,p)
    return out

def geom_coefficients(c,e):
    return (1,)+tuple(
        sum((-c)**(j-i)*comb(j-1,i-1) for i in range(1,min(e,j)+1))
        for j in range(1,6))

checks=0
for menu in combinations((-2,2,4,8),3):
    minimum_low=None
    minimum_high=None
    for heights in product(range(1,6),repeat=3):
        p=(1,)
        for c,e in zip(menu,heights):
            p=mul(p,geom_coefficients(c,e))[:6]
        a,b,c,d,e=p[1:]
        assert a==3 and -11<=b<=2 and abs(c)<=72 and abs(d)<=402 and abs(e)<=3308
        assert 26<=3*c-b*b<=180
        # z=k-180, k+3=183+z.
        def B(j,l):return (183*j-l,j)
        k=(180,1)
        lam,mu,nu,xi=B(a,b),B(b,c),B(c,d),B(d,e)
        L=power(lam,4)
        R=add(times(-1,power(mu,3)),times(2,mul(mul(lam,mu),nu)),
              times(-1,mul(power(lam,2),xi)),
              times(-1,mul(mul(k,lam),add(power(mu,2),times(-1,mul(lam,nu))))))
        lower=add(times(4,R),times(-3,L))
        upper=add(times(200,mul(lam,power(k,3))),times(-1,R))
        assert len(lower)==len(upper)==5
        assert min(lower)>0 and min(upper)>0,(menu,heights,lower,upper)
        minimum_low=min(lower) if minimum_low is None else min(minimum_low,*lower)
        minimum_high=min(upper) if minimum_high is None else min(minimum_high,*upper)
        checks+=1
    print(menu, 'least shifted coefficients',minimum_low,minimum_high)
assert checks==500
print(checks,'menu-height masks, both strict uniform coefficient comparisons certified')
