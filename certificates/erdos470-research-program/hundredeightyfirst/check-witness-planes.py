"""Exact polynomial, finite support and local arithmetic replay."""
from itertools import combinations_with_replacement
from math import isqrt
from fractions import Fraction as Q
from collections import Counter

def plus(*aa):
    return [sum(a[i] for a in aa if i<len(a)) for i in range(max(map(len,aa)))]
def mul(a,b):
    res=[0]*(len(a)+len(b)-1)
    for j,u in enumerate(a):
        for k,v in enumerate(b):
            res[j+k]+=u*v
    return res
def prod(vals):
    ans=[1]
    for v in vals: ans=mul(ans,v)
    return ans
def coeffs(x,y,z):
    p,q,r=[x,1],[y,1],[z,1]
    p2,q2=mul(p,p),mul(q,q)
    return plus(prod(([-6,2],plus(p2,p,[1]),plus(q2,q,[1]),plus(r,[1]))),
                prod(([0,-2],p2,q2,r)))
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
assert Q(47,46)**2 < Q(3,2)*(1-Q(1,47))
for xyz,val,threshold in [((-4,-2,2),[-702,824,-332,44],30433),((2,4,-10),[7938,6824,1996,188],271137)]:
    assert coeffs(*xyz)==val+[0,0,0]
    R=max(map(abs,xyz));A=sum(map(abs,val[:3]));lam=val[3]
    B=(lam-11)*(1+R)**3+2*(5*(1+R)**2+3*(1+R)+1)-(lam-1)
    assert threshold==1+max(2*R,16*(lam+A),A+3*R*(lam+1),A+B)
    assert threshold<3*47**3
    print('offsets',xyz,'excess coefficients',val,'threshold',threshold)
tab=[]
for x in range(-8,8,2):
    for y in range(x+2,8,2):
        z=-4-x-y
        if z in (x,y) or 0 in (x%3,y%3,z%3):
            continue
        lam=4*(x*x+x*y+y*y+3*x+3*y+1)
        if not 30<lam<=188:
            continue
        residues=[v for v in range(1,5) if all((3*v+t)%5 for t in (x,y,z))]
        if residues:
            tab.append((x,y,z,lam,residues))
assert tab==[(-4,-2,2,44,[2]),(2,4,-10,188,[3,4])]
print('all admissible offset patterns through coefficient 188:',tab)
ps=[p for p in range(47,189) if prime(p)]
bad=set()
for k in range(1,5):
    for z in combinations_with_replacement(ps,k):
        if 158<=sum(z)<=188:bad.add(frozenset(z))
mini=[]
for row in sorted(bad,key=lambda row:(len(row),sorted(row))):
    if not any(x<=row for x in mini): mini.append(row)
singles={47,53,59,61,79,83,89,163,167,173,179,181}
assert {next(iter(x)) for x in mini if len(x)==1}==singles
assert {x for x in mini if len(x)>1}=={frozenset((a,b)) for a in (67,71,73) for b in (97,101,103,107,109,113)}
assert {i+3*j for i in range(6) for j in range(6)}==set(range(21))
print('minimal forbidden support sizes',dict(sorted(Counter(map(len,mini)).items())))
def forms(t):
    w=3*t+1
    return 3*t+2,w*w-11,w*w+1,w*w+3
assert [v for v in range(1,7) if all(f%7 for f in forms(v))]==[1,2,3]
for l in (2,3,5):
    assert all(f%l for f in forms(43)) and 43%l
for l in range(11,191):
    if prime(l):
        assert any(all(f%l for f in forms(v)) for v in range(1,l))
print('deficit-one polynomial forms pass the claimed local tests')

# Exact index support lower bounds in the two cases of the 188 support rule.
for removed,count,height in [({67,71,73},170,2787),({97,101,103,107,109,113},186,3101)]:
    n=1;s=Q(1);k=0
    for p in range(47,2000,2):
        if not prime(p) or p in removed or p in singles:
            continue
        assert s<Q(3,2)*(1-Q(1,max(47,n)))
        n*=p;s*=Q(p,p-1);k+=1
        if s>=Q(3,2)*(1-Q(1,n)):
            break
    assert k==count and (3*n-10)**6>10**height
    print('188 support case excludes',sorted(removed),'cofactor rank floor',count,'full N > 10^',height)
