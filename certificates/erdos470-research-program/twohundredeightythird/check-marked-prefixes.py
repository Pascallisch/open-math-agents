#!/usr/bin/env python3
"""Exact checks for the two-product extremum, residue floors and Dot's bound."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,gcd
from random import Random

def subsets(seq):
    return (s for k in range(len(seq)+1) for s in combinations(seq,k))

def dot_value(Z,N,S,aa,pp):
    B=prod(F(a,p) for a,p in zip(aa,pp))
    return B <= Z+2*N*sum((F(1,p*a) for a,p in zip(aa,pp)),F(0))

def maximize(w,z,h,f,nonempty=False):
    k=len(w)
    order=sorted(range(k),key=lambda i:(z[i]-1)/(w[i]-1))
    cuts=[tuple(order[:j]) for j in range(1,k+1)]
    if nonempty:
        cuts+= [(i,) for i in range(k)]
    else:cuts+=[()]
    def obj(s):
        return h*prod(w[i] for i in s)-f*prod(z[i] for i in s)
    ordered=max(map(obj,cuts))
    exact=max(obj(s) for s in subsets(range(k)) if s or not nonempty)
    assert ordered==exact
    return exact

def sat_data(p,a):
    A=p**a
    sa=(p*A-1)//(p-1)
    w=F(A,p-1)
    z=F(p*A,p*A-1)
    rk=sa*(A-p+1)
    assert (z-1)/(w-1)==F(1,rk) and w/z==F(sa,p)>1
    return A,sa,w,z,rk

rng=Random(470)
abstract=0
for k in range(1,8):
    for _ in range(30):
        z=[F(rng.randrange(2,25),rng.randrange(1,12))+1 for _ in range(k)]
        w=[x+F(rng.randrange(1,13),rng.randrange(1,11)) for x in z]
        h=rng.randrange(1,17)
        f=rng.randrange(1,70)
        maximize(w,z,h,f)
        maximize(w,z,h,f,True)
        abstract+=2

ps=(3,5,7,11,13)
exact_subsets=abstract_number=0
for es in product(range(4),repeat=len(ps)):
    rows=[(p,*sat_data(p,e)) for p,e in zip(ps,es) if e]
    if not rows:continue
    N=prod(x[1] for x in rows);S=prod(x[2] for x in rows);E=S-2*N
    if E<=0:continue
    ws=[x[3] for x in rows]; zs=[x[4] for x in rows]
    k=len(rows); allsets=range(k)
    maximize(ws,zs,1,S)
    abstract_number+=1
    for ix in subsets(allsets):
        A=prod(rows[i][1] for i in ix);H=N//A
        SH=prod(rows[i][2] for i in allsets if i not in ix)
        C=prod(rows[i][0] for i in ix);D=prod(rows[i][0]-1 for i in ix)
        F0=SH*C-2*H*D
        assert F0>=1 and (S*prod(zs[i] for i in ix)-2*N)*F(D,A)==F0
        if SH%2==0:assert F0>=2 and F0%2==0
        if SH<2*H:
            assert dot_value(E,N,S,[rows[i][1] for i in ix],[rows[i][0] for i in ix])
        exact_subsets+=1

# The nonempty maximum can fail to be the first prefix.
p=[3,101];a=[4,1];N=3**4*5*7*101;S=121*6*8*102
info=[sat_data(x,y) for x,y in zip(p,a)]
w=[r[2] for r in info];z=[r[3] for r in info]
assert info[0][-1]==9559>102==info[1][-1]
assert maximize(w,z,2,S,True)==2*w[1]-S*z[1]
assert 2*w[1]-S*z[1]>2*w[0]-S*z[0]
assert max(2*w[0]-S*z[0],2*w[0]*w[1]-S*z[0]*z[1])<2*w[1]-S*z[1]
assert N==286335 and S-2*N==19746

# A necessary exact rational test can reject a guessed excess when
# the weakened Dot inequality does not reject it.
N=27;E=10
A,_,w,z,_=sat_data(3,3)
assert dot_value(E,N,2*N+E,[A],[3])
assert w>(2*N+E)*z-2*N

# Fixed reserve 7 is unitary in all relevant complements below.
p=[5,13,17,29,37]
N=7*prod(p);S=8*prod(q+1 for q in p)
for ss in subsets(range(len(p))):
    if not ss:continue
    P=prod(p[i] for i in ss);D=prod(p[i]-1 for i in ss);C=P
    SH=8*prod((p[i]+1) for i in range(len(p)) if i not in ss)
    assert (SH*C-2*(N//P)*D)%8==0

print(f"{abstract} abstract extrema; {abstract_number} abundant factorizations and {exact_subsets} exact saturated subset identities")
print("nonempty nonprefix singleton, strict comparison against weakened bound, and unitary reserve divisibility checked")
