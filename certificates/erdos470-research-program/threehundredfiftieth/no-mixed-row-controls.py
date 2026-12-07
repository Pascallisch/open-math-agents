from itertools import product
from math import prod
from fractions import Fraction as F

def sigma(p,a):
    return (p**(a+1)-1)//(p-1)

def record(exps,p,a,q,b,g):
    H=prod(r**e for r,e in exps.items())
    divs=sorted(prod(r**j for r,j in zip(exps,ex)) for ex in product(*(range(e+1) for e in exps.values())))
    assert divs[-1]==H
    prev=1
    for d in divs[:-1]:
        prev|=prev<<d
    s=sum(divs[:-1])
    assert all((prev>>j)&1 for j in range(g,s-g+1))
    steps=[j for j in range(s+1) if (prev>>j)&1]
    gap=max(v-u for u,v in zip(steps,steps[1:]))
    pP=p**a;qQ=q**b
    assert pP<=qQ and max(p,q)*gap<=s-2*g+1
    A=H*pP
    N=A*qQ
    S=(H+s)*sigma(p,a)*sigma(q,b)
    E=S-2*N
    all_f=exps|{p:a,q:b}
    deficiencies={r:2*N//r-(S//sigma(r,e))*sigma(r,e-1) for r,e in all_f.items()}
    assert min(deficiencies.values())>0 and E>=g
    T=q
    while T<pP:T*=q
    assert T<=qQ and T%q==0
    assert (H+s)*sigma(p,a)-A+T*s-2*g+1>=A
    bag=sorted([d*p**j for d in divs for j in range(a+1)]+[T*d for d in divs[:-1]])
    assert len(set(bag))==len(bag) and all(N%d==0 and d<N and not(d%p==d%q==0) for d in bag)
    m=(1<<(E+1))-1
    bs=[1]
    for d in bag:
        bs.append((bs[-1]|(bs[-1]<<d))&m)
    assert (bs[-1]>>E)&1
    target=E; picked=[]
    for i in reversed(range(len(bag))):
        if (bs[i]>>target)&1:continue
        d=bag[i]
        assert target>=d and (bs[i]>>(target-d))&1
        picked.append(d); target-=d
    assert sum(picked)==E and target==0
    print('N',N,'E',E,'H',H,'p^a',pP,'q^b',qQ,'used q height',T,'center radius / max gap',g,gap,
          'deficiencies',deficiencies,'available coins',len(bag),'witness',picked)

record({3:3,7:3},11,2,19,2,180)
record({3:5,7:2},13,2,17,2,136)
record({3:4,7:2},13,3,17,3,136)

# Independent rational checks of the uniform coefficient margins.
assert F(4,5)*F(13,35)>F(2,7)
assert F(10,11)*F(5,11)>F(2,5)
assert F(24,7)*F(13,35)>F(2,5)
assert (F(6,5)-F(1,49))*F(13,35)>F(2,5)

# A one-row certificate in which the actual q^b layer is not used at all.
H=3**8*7**4; p,a=13,2; q,b=19,3; P=p**a; Q=q**b; T=q*q; g=136
assert q<P<T<Q
divs=sorted(3**i*7**j for i in range(9) for j in range(5))[:-1]
s=sum(divs)
N=H*P*Q
S=(H+s)*sigma(p,a)*sigma(q,b)
E=S-2*N
f={3:8,7:4,p:a,q:b}
deficits={r:2*N//r-(S//sigma(r,e))*sigma(r,e-1) for r,e in f.items()}
assert min(deficits.values())>0 and E>=g
bag=1
for d in divs: bag|=bag<<d
mask=(1<<(s-2*g+1))-1
assert (bag>>g)&mask==mask
low=[j for j in range(g+1) if (bag>>j)&1]
gap=max(v-u for u,v in zip(low,low[1:]))
assert max(p,q)*gap<=s-2*g+1
v=g
u=(E-T*v-g)//P
w=E-T*v-P*u
assert g<=min(v,u,w)<=max(v,u,w)<=s-g
maxB=max(v,u,w)
hist=[1]
for d in divs:
    hist.append((hist[-1]|hist[-1]<<d)&((1<<(maxB+1))-1))
def sub(k):
    ans=[]
    for j in reversed(range(len(divs))):
        if (hist[j]>>k)&1:continue
        assert k>=divs[j] and (hist[j]>>(k-divs[j]))&1
        k-=divs[j]; ans.append(divs[j])
    assert k==0
    return ans
use=[T*j for j in sub(v)]+[P*j for j in sub(u)]+sub(w)
assert len(use)==len(set(use)) and sum(use)==E and all(N%d==0 and d<N and not(d%p==d%q==0) and d%q**3 for d in use)
print('N',N,'E',E,'height',Q,'used q row',T,'center radius / max gap',g,gap,'E=T*v+P*u+w',v,u,w,'witness',use)
