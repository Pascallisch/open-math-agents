from fractions import Fraction as F
from math import prod
from sys import argv
import json
P=(13,)+tuple(map(int,argv[1:4]))
assert len(P)==4 and all(x<y for x,y in zip(P,P[1:]))
L=int(argv[4]) if len(argv)>=5 else 8000000
primes=(5,7)+P
steps=tuple(2 if p==13 or any((p+1)%q==0 for q in primes if q!=p) else 1 for p in P)
def rep(p,e): return (p**(e+1)-1)//(p-1)
def block(p,e):return F(rep(p,e),p**e)
def upperbound(upper,lo):
    def may(p): return upper*F(p,p-1)**2>=2-F(6,17745*p**2)
    if not may(lo):return lo-1
    hi=2*lo
    while may(hi):hi*=2
    while hi>lo+1:
        p=(hi+lo)//2
        if may(p):lo=p
        else:hi=p
    return lo
def calc(rev):
    boxes=[]; nodes=0
    def walk(A,free):
        nonlocal nodes
        nodes+=1
        if any(rep(p,e)%q==0 for i,(p,e) in enumerate(zip(P,A)) if i not in free for q in primes if p!=q):return
        lower=F(192,105)*prod(block(p,e) for p,e in zip(P,A))
        if lower>=2:return
        upper=F(192,105)*prod(F(p,p-1) if i in free else block(p,e) for i,(p,e) in enumerate(zip(P,A)))
        minimum=105*prod(p**e for p,e in zip(P,A)) if rev else 17745
        if upper*F(L,L-1)**2 < 2-F(6,minimum*L**2):return
        if upper<2:
            lo=max(L,int(2/(2-lower)))
            hi=upperbound(upper,lo)
            if lo<=hi:boxes.append(dict(P=P,A=A,steps=steps,free=free,lo=lo,hi=hi))
            return
        i,*rest=free
        walk(A,rest)
        B=A[:]; B[i]+=steps[i];walk(B,rest+[i])
    walk([2,*steps[1:]],list(reversed(range(4))) if rev else list(range(4)))
    return nodes,boxes
print(json.dumps(dict(base=calc(False),reverse=calc(True)),indent=2))
