"""Recheck each normalized predecessor total independently by exact rational geometric sums."""
from math import isqrt
from bisect import bisect_left

limit=220000
spf=list(range(limit+1))
for d in range(2,isqrt(limit)+1):
    if spf[d]==d:
        for n in range(d*d,limit+1,d):
            if spf[n]==n:spf[n]=d
prime_list=[p for p in range(3,302) if spf[p]==p]
def divisors(n):
    divs=[1]
    while n>1:
        p=spf[n];power=1;old=divs[:]
        while n%p==0:
            power*=p;n//=p
            divs.extend(v*power for v in old)
    return divs

def inputs():
    count=seen=0
    for h in range(3,limit+1,2):
        ds=divisors(h);S=sum(ds);D=2*h-S
        if D<=0:continue
        for p in prime_list:
            if p*D>=2*h:break
            if not h%p:continue
            count+=1
            # Each d contributes a geometric string of divisors. At high shape c,
            # the normalized mass strictly below c is the sum over d of the
            # largest normalized term d/p^L<c times p/(p-1).
            # Scale every shape by a common power m with p h <= m < p² h.
            m=1
            while m<p*h:m*=p
            places=set()
            for d in ds:
                v=d*m
                while v>=min(h,p)*m:
                    if v!=h*m:places.add(v)
                    v//=p
            # Each pointer tracks the greatest normalized term strictly smaller
            # than the current shape. Begin with unit d low in its geometric row.
            layers=[d for d in ds]
            for c in sorted(places):
                total=0
                for j,d in enumerate(ds):
                    v=layers[j]
                    while v*p<c and v<d*m:v*=p
                    layers[j]=v
                    total+=v
                assert p*total>=(p-1)*c,(h,p,c)
                seen+=1
    print('independent marginal inequality:',count,'eligible core and prime pairs,',seen,'proper upper shapes checked')
    assert count==19792
if __name__=='__main__':inputs()
