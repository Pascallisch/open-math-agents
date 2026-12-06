"""Exact finite core library and envelope coverage in the at-most-2 even-block proof."""
from math import prod,isqrt
from itertools import combinations
from fractions import Fraction as F

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def rep(p,q):
    return (p**q-1)//(p-1)
def I(p,e):
    return F(rep(p,e+1),p**e)
S=(3,7,31,127)
TM=F(4,3*(2**13-2))
def tail(L,R):
    u=min(L,R)
    return 1/(1-TM-F(u,u-1)*(F(L,L-1)*F(R,R-1)-1))
def overlay(p):
    return F(p*p,p*p-1) if p in S else F(p,p-1)
def base(A):
    return prod((I(p,1) for p in A),start=F(1))
def N(f):
    return prod(p**e for p,e in f)
def E(f):
    return prod(rep(p,e+1) for p,e in f)-2*N(f)
sp=[p for p in range(3,314,2) if prime(p)]
def floor_it(p,L):
    for e in range(2,34,2):
        if rep(p,e+1)<L:continue
        if any(rep(p,e+1)%r==0 for r in sp):continue
        return e
    return 34
def witness(f):
    n=N(f);e=E(f)
    assert e>0,(f,e)
    ds=[1]
    for p,a in f:ds=[d*p**i for d in ds for i in range(a+1)]
    assert len(set(ds))==len(ds)
    ds=sorted((d for d in ds if d<=e and d<n),reverse=True)
    for skip in [None,*ds]:
        r=e;out=[]
        for d in ds:
            if d!=skip and d<=r:r-=d;out.append(d)
            if r==0:
                assert sum(out)==e and len(set(out))==len(out)
                assert all(1<=x<n and n%x==0 for x in out)
                return [n,e,out]
    raise ValueError((f,e))
anchors=([(3,6),(5,6),(7,1)],[(3,1),(5,6),(7,4),(31,1)])
def anchor(fs):
    d=dict(fs)
    return next((u for u in anchors if all(d.get(t,0)>=e for t,e in u)),None)
def masks(p,q,v,L,R):
    M=set(S)-{p,q,v}
    yes=[]
    for j in range(len(M)+1):
        for s in combinations(sorted(M),j):
            if any(set(t)<=set(s) for t in yes):continue
            ms=base(s)*(F(v,v-1) if v else 1)
            if ms*tail(L,R)*F(p,p-1)*F(q,q-1)>2:yes.append(s)
    return yes
def slope(L,R):
    return base(S)*tail(L,R)
def ints(x):
    return range(3,x.numerator//x.denominator+1,2)
def elevated(v,qv):
    L,R=rep(-v,qv),rep(v,qv)
    B=slope(L,R)*overlay(v)
    U=B*F(5,4)
    if v==3:
        # In a weird input with 5, 7 is absent. Without 5, neither
        # even overlay can exceed 11/10.
        U=max(U*F(7,8),B*F(11,10))
    if v==7:
        # With even 5, a candidate either contains a checked anchor
        # or has singleton 3 but lacks 31. Absence of 3 is deficient.
        assert B*F(5,4)*F(11,10)*F(3,4)<2
        U=max(U*F(31,32),B*F(9,8))
    assert U<2
    bd=F(2)/(2-U)
    Ps=[p for p in ints(bd) if p!=v and prime(p)]
    cert=[]
    for p,q in combinations(Ps,2):
        for s in masks(p,q,v,L,R):
            f=[(p,floor_it(p,L)),(q,floor_it(q,L)),(v,2*qv-1)]+[(t,1) for t in s]
            key=anchor(f)
            W=witness(key if key else f)
            assert N(f)%W[0]==0
            cert.append((p,q,s,W))
    return bd,cert
def nonelevated():
    L,R=317,19531
    B0=slope(L,R)
    bd=F(2)/(2-B0*F(5,4))
    cert=[]; left=[]
    for p in ints(bd):
        if p==5 or not prime(p):continue
        for s in masks(5,p,0,L,R):
            f=[(t,1) for t in s]+[(5,6),(p,floor_it(p,L))]
            if E(f)<=0:left.append((p,s))
            else:cert.append((p,s,witness(f)))
    return bd,cert,left
def check_exact_3_13():
    # Two pure odd outputs of the elevated block.
    L,R=547,1093
    assert prime(L) and prime(R) and (L,R)==(rep(-3,7),rep(3,7))
    # Under 354 an even block itself is impossible, because any
    # prime d | e+1 must occur as an order at an output (no ramification).
    checked=[]
    for p in range(5,354,2):
        if not prime(p):continue
        for q in (L,R):
            d=next(k for k in range(1,q) if (q-1)%k==0 and pow(p,k,q)==1)
            if d%2==0 or d<3 or not prime(d):continue
            r=rep(p,d);z=r
            for ell in (L,R):
                while z%ell==0:z//=ell
            assert z>1,(p,d)
            checked.append((p,d,z))
    # Covers every high odd exponent elsewhere, not just singleton tails.
    assert slope(L,R)*overlay(3)*F(353,352)**2<2
    return sorted(set(checked))
if __name__=='__main__':
    A=slope(317,331)
    assert A*overlay(3)<2 # zero evens
    assert A*overlay(31)*F(5,4)<2 # no elevation or high 31/127
    assert A*overlay(3)*F(11,10)<2 # elevated 3, one even not at 5
    assert A*overlay(7)*F(9,8)<2 # elevated 7, one even not at 5
    assert A*overlay(3)*F(5,4)*F(7,8)<2
    assert A*overlay(7)*F(5,4)*F(3,4)<2
    assert A*overlay(7)*F(5,4)*F(31,32)<2
    for v in anchors:print('old anchor',witness(v))
    for v,q in [(3,11),(7,7),(31,5),(127,5)]:
        b,C=elevated(v,q)
        print('elevated',v,'second/first even bases both <',float(b),'covered minimal masks',len(C))
        for r in C:print('certificate',v,r)
    print('exact 3^13 order rejections',check_exact_3_13())
    b,C,missing=nonelevated()
    print('no elevation','second even base <',float(b),'certified minimal masks',len(C),'residual masks',len(missing))
    for r in C:print('certificate',0,r)
    print('residuals',missing)
