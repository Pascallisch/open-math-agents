# Signed: Thing 2. Constructive literal certificate, exact Python stdlib.
from math import prod,isqrt
C=1155;H=1146
D=[d for d in range(1,C) if C%d==0];B={0:()}
for d in D:
    for z,T in list(B.items()):
        if z+d not in B:B[z+d]=T+(d,)
assert [i for i in range(1150) if i not in B]==[2,1147]
def choose(t,d,L,U,cap,include_low=True):
    if include_low:
        for j in (0,1):
            if L<=t-j*d<=U:return j
    a=max(3,-((U-t)//d));b=min(cap,(t-L)//d)
    return a if a<=b else None
def enlarge(func,A,p):
    assert 2*p<=A-2
    def rep(t):
        if t<=1:return func(t)
        j=choose(t,p,3,A,A)
        assert j is not None
        return func(t-p*j)+tuple(p*x for x in func(j))
    return rep,A*(p+1)
def joint(func,A,r,q):
    assert max(r,q-r)<=A-2 and q<3*r and A*(r+q)>=2*r*q+2
    assert A*r>=2*q+2 and (A-3)*(r+1)+1>=2*q
    L=A*(r+q+1);R=A*(r+1)
    def one(t):
        if t<=R:
            for u,v in ((0,0),(1,0),(0,1),(1,1)):
                w=t-u*r-v*q
                if 3<=w<=A:
                    return func(w)+tuple(r*x for x in func(u))+tuple(q*x for x in func(v))
            k=choose(t,r,3,A,A,False)
            assert k is not None
            return func(t-r*k)+tuple(r*x for x in func(k))
        j=choose(t,q,3*(r+1),R,A)
        assert j is not None
        y=t-q*j;k=choose(y,r,3,A,A,False)
        assert k is not None
        return func(y-r*k)+tuple(r*x for x in func(k))+tuple(q*x for x in func(j))
    def two(t):
        if t<=1:return func(t)
        k=choose(t,r*q,3,L,A)
        assert k is not None
        return one(t-r*q*k)+tuple(r*q*x for x in func(k))
    return two,A*(r+1)*(q+1)
P=(3,5,7,11,547,1291,611725831,897197887,978761347)
assert all(p>1 and all(p%d for d in range(2,isqrt(p)+1)) for p in P)
p,q,r,s,t=P[4:]
n=prod(P);sig=prod(p+1 for p in P);E=sig-2*n
assert E>0 and all(sig//(p+1)<2*n//p for p in P)
f,A=enlarge(B.__getitem__,H,p);f,A=enlarge(f,A,q)
assert 2*r>A-2 and s>A-2
assert 5*r>=3*prod(P[:6]) and 20*r<=19*prod(P[:6])
f,A=joint(f,A,r,s);f,A=enlarge(f,A,t)
V=sorted(f(E))
assert len(V)==len(set(V)) and all(n%d==0 and d<n for d in V) and sum(V)==E
print('N',n,'actual E',E,'divisors',len(V),V)
