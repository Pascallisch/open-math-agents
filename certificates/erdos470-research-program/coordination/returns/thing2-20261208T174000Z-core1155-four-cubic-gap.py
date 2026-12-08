"""Exact bivariate sign certificate for the four-block near-band at unbounded shifts."""
from math import comb, lcm
from itertools import product
from sympy import Poly, QQ, Rational, symbols, ceiling
L,s=symbols('L s')
P=lambda x:Poly(x,s,domain=QQ)
T=lambda x:Poly(x,L,s,domain=QQ)
X=T(L)
V=T(s+3) # d >= 3; s = d-3.

def expansion(a,b,hs):
    def factor(shift,h):
        x=P(s+3+shift)
        v=[P(1)]+[P(0) for _ in range(5)]
        for i in range(1,min(h,5)+1):
            for j in range(6-i):
                v[i+j]+=Rational((-1)**j*comb(i+j-1,j),3**(i+j))*x**j
        return v
    z=[P(1)]+[P(0) for _ in range(5)]
    for si,hi in zip((0,a,b),hs):
        w=factor(si,hi)
        z=[sum((z[i]*w[k-i] for i in range(k+1)),P(0)) for k in range(6)]
    assert z[1]==P(1)
    return P(1)-z[2],z[2]-z[3],z[3]-z[4]

def quot(a,b,hs,high):
    A,B,C=expansion(a,b,hs)
    K=A**3
    Q2=A**2; Q1=-A*B
    Q0=B**2-A*C-(P(0) if high else K)
    m=lcm(*(int(x.q) for y in (K,Q2,Q1,Q0) for x in y.all_coeffs()))
    assert all(x>=0 for x in K.all_coeffs()) and K.eval(0)>0
    return T((m*K).as_expr()),T((m*Q2).as_expr())*X**2+T((m*Q1).as_expr())*X+T((m*Q0).as_expr())

def physical(a,b,hs,upper):
    A=B=T(1)
    for offset,h in zip((0,a,b),hs):
        p=3*X+V+T(offset)
        if upper and h==4:
            A*=p; B*=p-T(1)
        else:
            A*=sum((p**k for k in range(h+1)),T(0)); B*=p**h
    W=(X-T(1))*A; D=X*B-W
    return B,W,D

def ratio(a,b,j,hs,high,upper):
    B,W,D=physical(a,b,hs,upper)
    if high:
        N=X*B
        if not upper:
            _,W1,D1=physical(a,b,(1,1,1),False)
            N=N*W1-3*D*D1
            D=D*W1
    else:
        N=W if upper and 4 in hs else W-X-(V+T(j))*Rational(1,6)
    return N,D

def leading(f):
    groups={}
    for (i,j),c in f.terms():
        groups.setdefault(i,{})[j]=c
    top=max(groups)
    return groups,top

def bound(f):
    groups,top=leading(f)
    lead=groups.pop(top)
    assert lead.get(0,0)>0 and min(lead.values())>0
    ell=max(lead)
    M=max([0]+[int(ceiling(Rational(max(v)-ell,top-i))) for i,v in groups.items()])
    below=[]
    for i,v in groups.items():
        g=top-i
        cap=ell+M*g
        w={k: sum(c*comb(M*g,k-j) for j,c in lead.items() if 0<=k-j<=M*g) for k in v}
        assert min(w.values())>0 and max(v)<=cap
        below.append((g,max(abs(v[k])/w[k] for k in v)))
    C=1
    while sum(x/Rational(C)**g for g,x in below)>=1:
        C*=2
    return M,C

def audit():
 counts=0; maxM=0; maxC=0
 peakM=peakC=None
 for a,b,j in ((2,6,-2),(4,6,2),(4,10,2),(6,10,2)):
    stats=[]
    for hs in product(range(1,5),repeat=3):
        for high in (False,True):
            K,Q=quot(a,b,hs,high)
            signs=[]
            for upper in (False,True):
                N,D=ratio(a,b,j,hs,high,upper)
                assert all(x.q==1 for x in K.coeffs()+Q.coeffs())
                R=K*N-D*Q
                assert R and R.degree(L)<D.degree(L)
                eps=1 if R.LC()>0 else -1
                signs.append(eps)
                for f in (eps*R,D-eps*R):
                    m,c=bound(f)
                    if m>maxM: maxM=m;peakM=(a,b,j,hs,high,upper,m,c)
                    if c>maxC: maxC=c;peakC=(a,b,j,hs,high,upper,m,c)
                counts+=1
            assert signs[0]==signs[1]
    print((a,b,j),counts,maxM,maxC,flush=True)
 print('final',counts,maxM,maxC,peakM,peakC,flush=True)
 assert (counts,maxM,maxC)==(1024,3,65536)
if __name__=='__main__': audit()
