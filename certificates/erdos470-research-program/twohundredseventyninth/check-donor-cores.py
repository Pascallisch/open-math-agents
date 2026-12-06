#!/usr/bin/env python3
from itertools import permutations
from math import prod,gcd,isqrt,factorial
F={3:1,5:1,7:1,11:2,23:2,47:1}
parents={11:47,23:47}
cut={11:1,23:1}
def sigma(p,a): return sum(p**j for j in range(a+1))
def sig(n):
    z=isqrt(n)
    return sum(d+(n//d if d*d!=n else 0) for d in range(1,z+1) if n%d==0)
N=prod(p**e for p,e in F.items())
S=prod(sigma(p,e) for p,e in F.items())
E=S-2*N
assert (N,S,E)==(315884415,677827584,46058754)
for p,q in parents.items():
    f=cut[p]
    need=sigma(p,f)//gcd(sigma(p,f),sigma(p,F[p]))
    assert sigma(q,F[q])%need==0
stages=[]
for p,e in F.items():
    f=cut.get(p,0)
    if f:
        stages.append((p,p**f))
    stages.append((p,p**(e-f)))
assert max(m for _,m in stages)==47
H=1
for _,j in stages:
    H*=j
    assert N%H==0 and S%sig(H)==0
H=105*121*23
V=N//H
T=1+isqrt(E*30)
assert T==37173 and T<=H<T*47
assert gcd(H,V)==23
g=gcd(2*H,sig(H))
M=sig(H)//g
X=N-9
low=(X+H-1)//H
hi=(X+29)//H
assert E%g==0 and M>hi-low
res=(-(E//g)*pow(2*H//g,-1,M))%M
assert low+(res-low)%M==V
def order_ok(order,forest):
    idx={p:i for i,p in enumerate(order)}
    return all(idx[p]<idx[q] for p,q in forest.items())
tested=0
for forest in ({},{11:47,23:47},{11:23,23:47},{3:7,5:7,11:47,23:47},{3:5,5:7,7:47,11:23,23:47}):
    def subtree(v):
        return 1+sum(subtree(x) for x,q in forest.items() if q==v)
    hooks=prod(subtree(v) for v in F)
    good=sum(order_ok(p,forest) for p in permutations(F))
    assert good*hooks==factorial(len(F))
    tested+=1
print(f"{tested} forest order controls; both successive square splits compatible; 529 -> 47")
print(f"N={N}, E={E}, T={T}, H={H}, inverse V={V}")
