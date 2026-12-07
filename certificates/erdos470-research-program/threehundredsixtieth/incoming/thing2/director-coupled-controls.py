"""Independent exact planted outputs at arbitrary positions and heights."""
from math import gcd,isqrt
from random import Random
from collections import Counter
rng=Random(1989)
primes=[z for z in range(3,138,2) if all(z%p for p in range(3,isqrt(z)+1,2))]
S=lambda p,k: (p**(k+1)-1)//(p-1)
count=Counter()
for _ in range(2500):
    while True:
        u,v=rng.sample(primes,2)
        b,c=rng.randint(1,10),rng.randint(1,10)
        Z=u**b*v**c; W=S(u,b)*S(v,c)
        if gcd(Z,W)==1:break
    ell=next(r for r in primes if W%r and r not in (u,v))
    s=(-pow(W,-1,Z))%Z
    if s%2:s+=Z
    s+=2*Z*((-((s*W+1)//Z)*pow(2*W,-1,ell))%ell+ell)
    while gcd((s*W+1)//Z,u*v)>1:s+=2*ell*Z
    t=(s*W+1)//Z
    D=t-s
    assert t%2 and not s%2 and t%ell==0 and t>ell and D>0 and gcd(t,s)==1 and t*Z-s*W==1
    U,V=S(u,b-1),S(v,c-1)
    x,y=D*u-t,D*v-t
    assert (x if u>v else y)>0
    a,beta=t*u**b-s*S(u,b),t*v**c-s*S(v,c)
    assert a==x*U+D>0 and beta==y*V+D>0
    alpha,C=t*(1+s*V),t*(1+s*U)
    assert (alpha-D*u)%a==0 and (C-D*v)%beta==0
    ma,mb=(alpha-D*u)//a,(C-D*v)//beta
    assert ma>=2 and mb>=2 and ma%2==mb%2==0
    if x>0 and y>0:assert ma*mb*x*y<(t*s)**2
    if c==1:
        assert (t*alpha**b+D**b)%a==0
    count['signs',x>0,y>0]+=1
    count['both repeated']+=b>=2 and c>=2
    count['one singleton']+=(b==1)^(c==1)
    count['both singleton']+=b==c==1
for k,v in count.items(): print(k,v)
