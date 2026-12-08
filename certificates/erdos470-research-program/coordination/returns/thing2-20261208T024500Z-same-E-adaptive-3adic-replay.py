# Signed: Thing 2. Python 3 standard library; no nonexact arithmetic.
from math import isqrt,prod
from itertools import product

def sigma(p,a):return (p**(a+1)-1)//(p-1)
def divs(F): return sorted(prod(p**i for (p,_),i in zip(F,e)) for e in product(*(range(a+1) for p,a in F)))
def bundled(F,p,b):
    a = dict(F)[3]
    rest=[(q,e) for q,e in F if q not in (3,p)]
    g=2 if p%3==2 else 3
    Z=[d*p**j*sigma(p,g-1)//3 for d in divs(rest) for j in range(0,b+1,g)]
    n=prod(q**e for q,e in F)
    return sorted(Z+[d for d in divs([(q,e-(q==3)) for q,e in F]) if d!=n//3])
def reach(C,t):
    B=1
    for c in C:
        if c<=t: B=(B|(B<<c))&((1<<(t+1))-1)
    return B

def census(bound):
    spf=list(range(bound+1))
    for p in range(3,isqrt(bound)+1,2):
        if spf[p]!=p:continue
        for n in range(p*p,bound+1,2*p):
            if spf[n]==n:spf[n]=p
    counts=[0]*5
    for n in range(3,bound+1,6):
        F=[];v=n
        while v>1:
            p=spf[v];a=0
            while v%p==0:v//=p;a+=1
            F.append((p,a))
        S=prod(sigma(p,a) for p,a in F);E=S-2*n
        if E<=0:continue
        counts[0]+=1
        dels=[S//sigma(p,a)*sigma(p,a-1) for p,a in F]
        if any(x>=2*n//p for x,(p,a) in zip(dels,F)):continue
        counts[1]+=1
        sup=[(p,a) for p,a in F if p!=3 and sigma(p,a)%3==0]
        if not sup:continue
        counts[2]+=1
        assert E%3==0
        T=E//3
        bits=[reach(bundled(F,p,b),T) for p,b in sup]
        if len(sup)==1:counts[3]+=1
        if any(B>>T&1 for B in bits):continue
        counts[4]+=1
        def rec(C,T):
            if T==0:return []
            if not C:return None
            c=C[0]
            if c<=T:
                v=rec(C[1:],T-c)
                if v is not None:return [c]+v
            return rec(C[1:],T)
        D=[d for d in divs(F) if d<n and d<=E]
        repair=rec(D,E)
        print(n,F,E,dels,sup,counts,flush=True)
        for (p,b),B in zip(sup,bits):
            print('bundle coins', [c for c in bundled(F,p,b) if c<=T], 'reachable', [i for i in range(T+1) if B>>i&1], flush=True)
        print('repair',repair,flush=True)
        if len(sup)==1:return n,F,E,repair,counts
if __name__=='__main__':
    import sys
    print('done',census(int(sys.argv[1]) if len(sys.argv)>1 else 8925))

def core_records(a,b):
    C=3**a*5**b
    out=[(d,) for d in divs([(3,a),(5,b)]) if d%3==0 and d<C]
    out.extend((5**j,5**(j+1)) for j in range(0,b,2))
    return out

def check_complete(records,N):
    D=[d for B in records for d in B]
    assert len(D)==len(set(D)) and all(d<N and N%d==0 for d in D)
    assert all(sum(B)%3==0 for B in records)
    S=0
    for c in sorted(sum(B)//3 for B in records):
        assert c<=S+1,(N,S,c)
        S+=c
    return S

def core_regression():
    shapes=[(1,1),(2,1)]+list(product(range(3,14),range(1,19)))
    for a,b in shapes:
        C=3**a*5**b
        s=check_complete(core_records(a,b),C)
        assert 3*s==sigma(3,a)*sigma(5,b)-C-(5**b if b%2==0 else 0)
    C=3**3*5**2; N=C*11
    s=check_complete(core_records(3,2),C)
    records=[tuple(d*x for x in B) for d in [1,11] for B in core_records(3,2)]
    assert s==180 and 11<=s+1 and check_complete(records,N)==2160
    assert sigma(3,3)*sigma(5,2)*12-2*N==30
    assert all(sum(divs([(q,e-(q==p)) for q,e in [(3,3),(5,2),(11,1)]]))<2*N//p for p in (3,5,11))
    assert all(B in records for B in [(1,5),(9,),(15,)])
    assert reach(bundled([(3,3),(5,2),(11,1)],11,1),10)>>10&1
    print(len(shapes),'complete core controls; tiled N=7425 actual E=30, repair 1+5+9+15')

if __name__=='__main__':
    core_regression()
