"""Literal lift controls and independent closed minimum versus convolution."""
from collections import Counter
from itertools import product
from math import gcd, inf
from random import Random

def val(n,l):
    e=0
    while n%l==0:
        n//=l
        e+=1
    return e

def spectrum(y,e,l):
    L=l-1
    g=gcd(e,L)
    if pow(y,L//g,l)!=1:
        return set(),inf
    k=val(e+1,l)
    if y==1:
        return ({k} if g==1 else {0,k}),inf
    if pow(y,e+1,l)==1:
        return (set() if g==1 else {0}),k+1
    return {0},inf

def allowed(y,e,l,bound):
    A,U=spectrum(y,e,l)
    return {a for a in A if a<=bound}|(set(range(U,bound+1)) if U<=bound else set())

for l in (3,5,7,11,13):
    mod=l**3
    for e in range(1,51):
        exact={y:set() for y in range(1,l)}
        for x in range(1,mod):
            if x%l==0:
                continue
            a=sum(pow(x,i,mod) for i in range(e+1))%mod
            if a:
                exact[pow(x,e,l)].add(val(a,l))
        assert exact=={y:allowed(y,e,l,2) for y in range(1,l)},(l,e)

def lowest(y,e,l):
    a,U=spectrum(y,e,l)
    return min(a|{U})

def dp(e,l):
    tab={1:0}
    for a in e:
        out={}
        for u,v in tab.items():
            for y in range(1,l):
                z=u*y%l
                cost=v+lowest(y,a,l)
                if cost<out.get(z,inf):
                    out[z]=cost
        tab=out
    return tab

def closed(e,l):
    L=l-1; G=set(range(1,l));B={1};H=[];K0=0;full=0
    for a in e:
        g=gcd(a,L)
        if g>1:
            B={x*pow(y,a,l)%l for x in B for y in G}
        elif (a+1)%L==0:
            K0+=val(a+1,l);full+=1
        else:
            H.append(a)
    if not H:
        return {r:K0+(r not in B) for r in (G if full else B)}
    if len(H)==1:
        a=H[0]; lim=1 if full else inf
        return {r:K0+min(lim,min(lowest(r*b%l,a,l) for b in B)) for r in G}
    if any(sum(lowest(r,a,l)==0 for r in G)>L//2 for a in H):
        return dict.fromkeys(G,K0)
    half={r for r in G if pow(r,L//2,l)==1}
    if not B<=half:
        return dict.fromkeys(G,K0)
    cost=min(val(a+1,l) for a in H)
    if full:cost=min(cost,1)
    return {r:K0+cost*((r in half)!=(len(H)%2==0)) for r in G}

rand=Random(470)
counts=Counter()
for l in (3,5,7,11,13,17,19,29,31):
    profiles=([a] for a in range(1,3*l+1))
    tests=list(profiles)+[[rand.randrange(1,4*l+1) for _ in range(rand.randrange(1,10))] for _ in range(120)]
    if l==5:
        tests += [[9,9],[9,9,3],[9,9,2],[9,9,4],[9,9,5],[9,9,9]]
    for es in tests:
        assert dp(es,l)==closed(es,l),(l,es)
        counts[l]+=1
assert dp([9,9],5)=={1:0,2:1,3:1,4:0}
print('Lift controls: all residues mod ell^3; ell=3,5,7,11,13; exponents 1..50.')
print('Closed minimum matched by convolution',dict(counts))
