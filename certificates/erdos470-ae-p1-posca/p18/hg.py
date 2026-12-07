"""Certified Howgrave-Graham search for divisors x of N in a residue class:
x = d*r - C, r in [r_lo, r_hi], x >= B (lower bound of interval). gcd(d,N)=1.
Returns list of r (all candidates) or None if the certificate fails."""
import cypari2
from gmpy2 import mpz, isqrt, invert
pari=cypari2.Pari(); pari.allocatemem(2*10**9, silent=True) if hasattr(pari,'allocatemem') else None

def polmul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): out[i+j]+=x*y
    return out

def hg_interval(N,d,C,r_lo,r_hi,B,m,t,return_norm=False):
    N=int(N);d=int(d);C=int(C)
    rc=(r_lo+r_hi)//2; X=max(rc-r_lo,r_hi-rc)+1
    e=int(((d*rc-C)*int(invert(d,N)))%N)   # f(z)=z+e, f(z0)=d^{-1}x mod N
    f=[e,1]
    fp=[[1]]
    for i in range(1,m+1): fp.append(polmul(fp[-1],f))
    rows=[]
    for i in range(m): rows.append([c*N**(m-i) for c in fp[i]])
    for j in range(t): rows.append([0]*j+fp[m])
    n=len(rows)
    M=[[ (rows[i][k]*X**k if k<len(rows[i]) else 0) for k in range(n)] for i in range(n)]
    L=pari.matrix(n,n,[M[i][k] for i in range(n) for k in range(n)])
    T=pari.qflll(L.mattranspose())        # columns = basis vectors
    R=(L.mattranspose()*T)
    # first reduced vector
    v=[int(R[k,0]) for k in range(n)]
    norm2=sum(x*x for x in v)
    # certificate: sqrt(n)*||h(zX)|| < B^m  <=> n*norm2 < B^(2m)
    ok = n*norm2 < int(B)**(2*m)
    if not ok: return None, dict(n=n,X=X,ok=False,log2_margin=0,ratio_log10=(len(str(n*norm2))-len(str(int(B)**(2*m))))/2)
    assert all(v[k]%X**k==0 for k in range(n))
    h=[v[k]//X**k for k in range(n)]
    P=pari.Pol(list(reversed(h)),'z')
    roots=[int(z) for z in pari.polrootsint(P)] if hasattr(pari,'polrootsint') else None
    if roots is None:
        fac=pari.factor(P); roots=[]
        for i in range(int(pari.matsize(fac)[0])):
            q=fac[i,0]
            if int(pari.poldegree(q))==1:
                a1=int(pari.polcoef(q,1)); a0=int(pari.polcoef(q,0))
                if a0%a1==0: roots.append(-a0//a1)
    cands=[rc+z for z in roots if abs(z)<=X and r_lo<=rc+z<=r_hi]
    hits=[r for r in cands if N%(d*r-C)==0]
    import math
    margin=math.log2(int(B)**(2*m))-math.log2(n*norm2)
    return hits, dict(n=n,X=X,ok=True,roots=len(roots),log2_margin=round(margin,2))
