"""Direct finite field counts, plus exact abundance/residual controls."""
from itertools import product
from math import prod,gcd
from random import Random
from sympy import primerange

def chi(a,l):
    z=pow(a%l,(l-1)//2,l)
    return -1 if z==l-1 else z

def F(p,e):
    return (p**(e+1)-1)//(p-1)

profiles=[
    ((2,2),(1,1)),((4,4),(1,1)),((4,6),(1,1)),
    ((2,4,3),(1,1,0)),((4,3,5),(1,0,0)),
    ((3,5),(0,0)),((4,),(1,)),((3,),(0,)),
]
fixed_checks=variable_checks=actual=0
for l in primerange(3,34):
    units=range(1,l)
    for L,h in profiles:
        k=len(L)
        sets=[{u for u in range(2,l) if pow(u,d,l)==1} for d in L]
        B=(l-1)**k-prod(l-1-len(R) for R in sets)
        sign_sum=0
        trigger=0
        by_sign={1:0,-1:0}
        for qs in product(units,repeat=k):
            if any(q in R for q,R in zip(qs,sets)):
                trigger+=1
                sig=chi(prod(q for q,a in zip(qs,h) if a),l)
                sign_sum+=sig
                by_sign[sig]+=1
        assert trigger==B
        direct_var=sum(by_sign[-chi(-2*E*K,l)] for E in units for K in [l-1])
        assert direct_var==(l-1)*B//2
        variable_checks+=1
        if sum(h)>=2:
            prod_complement=prod(
                -sum(chi(u,l) for u in R) if a else l-1-len(R)
                for a,R in zip(h,sets))
            assert sign_sum==-prod_complement
            for E in (1,2,4,6,7,11):
                if not E%l:continue
                for K in (1,3,5,11):
                    if not K%l:continue
                    target=chi(-2*E*K,l)
                    assert by_sign[-target]==(B+target*prod_complement)//2
                    fixed_checks+=1
rng=Random(297)
ps=[3,5,7,11,13,17,19,23]
for _ in range(220):
    n=rng.randrange(4,9)
    p=ps[:n];a=rng.choices(range(1,7),k=n)
    N=prod(q**h for q,h in zip(p,a))
    S=prod(F(q,h) for q,h in zip(p,a));E=S-2*N
    if E<=0:continue
    k=rng.randrange(1,n+1)
    K=prod(q for q,h in zip(p[k:],a[k:]) if h%2)
    for l in primerange(3,90):
        if E%l==0 or any(q%l==0 for q in p[:k]):continue
        if any(q%l!=1 and pow(q,h+1,l)==1 for q,h in zip(p[:k],a[:k])):
            assert S%l==0 and N%l!=0 and K%l!=0
            assert chi(K*prod(q for q,h in zip(p[:k],a[:k]) if h%2),l)==chi(-2*E,l)
            actual+=1
assert actual>100
print(f'{fixed_checks} fixed-excess tuple densities, {variable_checks} variable-excess tuple densities, and {actual} actual abundant-factor controls')
