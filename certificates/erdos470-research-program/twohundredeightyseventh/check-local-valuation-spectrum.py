"""Exact direct unit-product and output-valuation replay, including total valuation."""
from math import gcd
from random import Random
from collections import defaultdict

def val(x,p,cap):
    i=0
    while i<cap and x%p==0:
        i+=1;x//=p
    return i

def addition(p,I,a,b):
    h=min(a[0],b[0])
    minimal=[s for j,s in (a,b) if j==h]
    if False in minimal:return (h,False)
    if len(minimal)==1:return (h,True)
    if p==2:return (h+1,False)
    return (h,False)

def prediction(p,M,e,u,f):
    I=M-2 if p==2 else M-1
    if p==2:
        c=None
        if e%2==0:fixed=0
        elif u==1:fixed=val(e+1,p,M)
        else:c=1+val(e+1,p,M)
    else:
        d=1
        while pow(u,d,p)!=1:d+=1
        c=None
        if d==1:fixed=val(e+1,p,M)
        elif (e+1)%d!=0:fixed=0
        else:c=1+val(e+1,p,M)
    if c is None:
        if f!=fixed:return
        k,sh=0,False
    elif f==M:k,sh=max(0,M-c),False
    elif f<c:return
    else:k,sh=f-c,True
    k=min(I,k+val(e,p,I))
    return k,sh and k<I

def block(p,M,e,u):
    mod=p**M
    tame_mod=4 if p==2 else p
    out=defaultdict(set)
    for q in range(u,mod,tame_mod):
        pe=ss=1
        for _ in range(e):
            pe=pe*q%mod;ss=(ss+pe)%mod
        out[val(ss,p,M)].add(pe)
    return out

def lift(p,M,u):
    if p==2:return 1 if u==1 else p**M-1
    return pow(u,p**(M-1),p**M)

def image(p,M,k,sh,tame):
    mod=p**M; I=M-(2 if p==2 else 1)
    gen=5 if p==2 else 1+p
    return {tame*pow(gen,i,mod)%mod for i in range(0,p**I,p**k)
            if not sh or (i//p**k)%p}

rng=Random(287)
patterns=totals=blocks=0
for p,M in [(2,i) for i in range(3,8)]+[(3,i) for i in range(1,6)]+[(5,i) for i in range(1,4)]+[(7,2),(11,2)]:
    mod=p**M; I=M-(2 if p==2 else 1)
    us=[1,3] if p==2 else list(range(1,p))
    for _ in range(72):
        n=rng.randrange(1,9)
        es=[rng.choice([1,2,3,4,5,6,7,8,9,11,12,15,17,19,23,24,26,29,31,62]) for _ in range(n)]
        uu=rng.choices(us,k=n)
        bs=[block(p,M,e,u) for e,u in zip(es,uu)]
        total_tame=1
        A={0:{1}}
        P={0:{(I,False)}}
        for e,u,B in zip(es,uu,bs):
            C={}
            for f in range(M+1):
                pred=prediction(p,M,e,u,f)
                assert (pred is not None)==(f in B)
                if pred is not None:
                    assert image(p,M,*pred,pow(lift(p,M,u),e,mod))==B[f]
                    C[f]=pred
                blocks+=1
            nx=defaultdict(set);px=defaultdict(set)
            for k,U in A.items():
                for f,V in B.items():nx[min(M,k+f)].update(x*y%mod for x in U for y in V)
            for k,U in P.items():
                for f,V in C.items():px[min(M,k+f)].update(addition(p,I,x,V) for x in U)
            total_tame=total_tame*pow(lift(p,M,u),e,mod)%mod
            assert {k:set().union(*(image(p,M,*z,total_tame) for z in ss)) for k,ss in px.items()}==nx
            A,P=nx,px
            totals+=1
        for _ in range(3):
            f=[rng.choice(list(B)) for B in bs]
            direct={1}; state=(I,False)
            for e,u,v,B in zip(es,uu,f,bs):
                state=addition(p,I,state,prediction(p,M,e,u,v))
                direct={x*y%mod for x in direct for y in B[v]}
            assert direct==image(p,M,*state,total_tame)
            patterns+=1

A=block(3,5,1,2)[2];B=block(3,5,1,2)[3]
assert all(val((x*y-1)%243,3,5)==2 for x in A for y in B)
A=block(2,5,1,3)[2];B=block(2,5,1,3)[3]
assert {x*y%8 for x in A for y in A}=={1}
assert {x*y%8 for x in A for y in B}=={5}
print(f'{blocks} block prescriptions, {patterns} fixed valuation vectors and {totals} aggregate spectra match exact residue products')
print('Two-donor 3-adic and 2-adic control examples confirmed')
