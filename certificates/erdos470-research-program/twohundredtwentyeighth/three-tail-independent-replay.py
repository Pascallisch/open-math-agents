#!/usr/bin/env python3
"""Independent evaluation of stored degree identities and small-core tails."""
from itertools import combinations, combinations_with_replacement, permutations
from math import isqrt, prod
from pathlib import Path
import json

root=Path(__file__).resolve().parents[1]
rows=json.loads((root/'twohundredtwentyeighth/polynomial-certificates.json').read_text())
H0=6578560; A=16
values=range(4-2*A,A+1,2)
masks=set(permutations((1,2,2)))
expected=set()
for a in combinations(values,3):
    if sum(a)==4:
        expected.update((a,e) for e in masks)
    elif sum(a)>=6:
        expected.add((a,(1,1,1)))
assert len(expected)==394
seen=set(); largest=0
for row in rows:
    a=tuple(row['offsets']); e=tuple(row['exponents']); key=(a,e)
    assert key in expected and key not in seen
    seen.add(key); used=set()
    for ty,vec,count in row['certificate']:
        vec=tuple(vec)
        assert ty in ('r','h') and (ty,vec) not in used
        used.add((ty,vec))
        assert len(vec)==3 and all(0<=v<=q for v,q in zip(vec,e))
        if ty=='r': assert count==1 or 6<=count<=H0-12
        else: assert count==1 and vec!=e
        largest=max(largest,count)
    # Both sides are polynomials of degree at most 1+sum(e).
    for h in range(sum(e)+2):
        ps=[h-q for q in a]
        lhs=(2*h-6)*prod(sum(p**j for j in range(k+1)) for p,k in zip(ps,e))-2*h*prod(p**k for p,k in zip(ps,e))
        rhs=sum(count*(h if ty=='h' else 1)*prod(p**j for p,j in zip(ps,vec)) for ty,vec,count in row['certificate'])
        assert lhs==rhs, (a,e,h)
assert seen==expected and largest==6578546

# On H>=H0, these are quadratic in H; nonpositive forward
# differences at H0 certify all later values negative.
def neg_quad(f):
    # Inputs have algebraic degree at most four. Their forward differences
    # independently certify that the cubic and quartic terms cancel.
    v=[f(H0+i) for i in range(5)]
    differences=[]
    while v:
        differences.append(v[0])
        v=[v[i+1]-v[i] for i in range(len(v)-1)]
    assert differences[0]<0 and differences[1]<=0 and differences[2]<=0
    assert differences[3:]==[0,0]

def sat(h,a):
    p=[h-x for x in a]
    return (2*h-6)*prod(p)-2*h*prod(x-1 for x in p)

def one(h,a,i):
    p=[h-x for x in a]; rest=[p[j] for j in range(3) if j!=i]
    return (2*h-6)*p[i]*prod(x+1 for x in rest)-2*h*(p[i]-1)*prod(rest)

n0=n1=0
for a in combinations_with_replacement(range(2-2*A,A+1,2),3):
    if sum(a)==2:
        neg_quad(lambda h:sat(h,a));n0+=1
for a in combinations(values,3):
    if sum(a)==4:
        for i in range(3):neg_quad(lambda h:one(h,a,i));n1+=1
assert (n0,n1)==(56,120)

def prime(n):return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def saturated(H,s,ps):
    return s*prod(ps)>2*H*prod(p-1 for p in ps)
# For H=315 the smallest p,q give an upper bound <325 on r;
# increasing p or q decreases the saturated index.
H=315;s=624;p,q=307,311
assert all(prime(x) for x in (p,q))
assert not any(prime(x) and H%x for x in range(299,307))
assert not any(prime(x) and H%x for x in range(308,311))
assert not saturated(H,s,(p,q,325))
P=[x for x in range(299,325) if prime(x) and H%x]
triples={t for t in combinations(P,3) if saturated(H,s,t)}
assert triples=={(307,311,313),(307,311,317),(307,313,317),(311,313,317)}
# H=1155: the first three admissible primes already saturate below 2.
H=1155;s=2304
P=[x for x in range(1139,1164) if prime(x) and H%x]
assert P[:3]==[1151,1153,1163]
assert not saturated(H,s,tuple(P[:3]))
print('verified',len(rows),'polynomial identities,',n0,'boundary and',n1,'one-repeat signs; max coefficient',largest)
print('315 saturated triples:',sorted(triples),'1155: none')

small={
 ((307,311,313),(1,1,1)):((307*311,16),(307,93),(1,43)),
 ((307,311,317),(1,1,1)):((307*311,8),(307,149),(1,243)),
 ((307,313,317),(1,1,1)):((307*313,4),(307,122),(1,156)),
 ((311,313,317),(1,2,2)):((311*313*313,20),(311*313,152),(311,281),(1,291)),
 ((311,313,317),(2,1,2)):((311*311*313,28),(311*311,246),(311,58),(1,258)),
 ((311,313,317),(2,2,1)):((311*311*313,44),(311*311,108),(311,280),(1,98)),
}
S={0}
for d in range(1,315):
    if 315%d==0:S|={x+d for x in S}
for (ps,e), terms in small.items():
    assert len({w for w,c in terms})==len(terms)
    assert all(c in S for w,c in terms)
    P=prod(p**k for p,k in zip(ps,e))
    assert all(P%w==0 for w,c in terms)
    target=624*prod(sum(p**j for j in range(k+1)) for p,k in zip(ps,e))-630*P
    assert target>0 and target==sum(w*c for w,c in terms)
# The three last certificates concern the only T=4 triple;
# singleton saturation for each choice of repeated base is below two.
ps=(311,313,317)
for i,p in enumerate(ps):
    q=[ps[j] for j in range(3) if j!=i]
    assert 624*p*prod(x+1 for x in q) < 630*(p-1)*prod(q)
print('all six small-core proper-row certificates and one-repeat bounds verified')
