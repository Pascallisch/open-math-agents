"""Exact local phase counts for normalized terminal product masks."""
from math import gcd
from itertools import product
def local(l,t,s,c,omit_succ=False):
    d=t-s
    def chi(a):
        a%=l
        return 0 if not a else (1 if pow(a,(l-1)//2,l)==1 else -1)
    if s%l==0:
        z=c*pow(t,-1,l)%l
        return 0 if not z else (l+chi(z))//2-int(omit_succ)
    if omit_succ and t%l==c%l==0:return 0
    K=t*s+d*c
    if not d%l: baseline=(l+1)//2
    elif not K%l:baseline=l
    else:baseline=(l+chi(K))//2
    return baseline-1-int(omit_succ and bool((t*c)%l))

def actual(l,t,s,c,omit_succ):
    d=t-s
    x=c*pow(t,-1,4*s)%(4*s)
    y=(d*x-s-c)//s
    assert t*x-s*(x+y+1)==c
    squares={k*k%l for k in range(l)}
    n=0
    for j in range(l):
        z=(x+4*s*j)%l
        w=(y+4*d*j)%l
        n+=bool(z and (w*w-4*z)%l in squares and (not omit_succ or (z+w+1)%l))
    return n
n=0
for l in (3,5,7,11,13,17,19,23,29,31,37):
    for t,s,c in product(range(1,32,2),range(1,19),range(-8,13)):
        if gcd(t,s)>1:continue
        for omit in (False,True):
            assert local(l,t,s,c,omit)==actual(l,t,s,c,omit),(l,t,s,c,omit)
            n+=1
print(n,'literal affine masks checked, including zero, negative and positive residuals')
