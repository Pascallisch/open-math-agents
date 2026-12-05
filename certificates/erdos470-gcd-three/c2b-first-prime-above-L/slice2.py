# Sharp slice: for every prime q in (L, 787290] and every prime r in (q, q+L], every admissible excess value
# E=210e, gcd(e,42)=1 (forced: v2(E)=v3(E)=v7(E)=1), up to Fmax(q) lies in P(C q r).
# every multiple of 210 in [210, Fmax(q)] lies in P(C q r) (rows Y(C) + qY(C) + rY(C)).
import numpy as np
from sympy import divisors, primerange
C=906465; divs=divisors(C); sig=sum(divs); s=sig-C; L=s-183
Y=np.zeros(sig+1,dtype=bool); Y[0]=True
for d in divs: Y[d:]|=Y[:sig+1-d].copy()
Yidx=np.flatnonzero(Y)
def inY(w):
    ok=(w>=0)&(w<=sig); out=np.zeros(w.shape,bool); out[ok]=Y[w[ok]]; return out
def inS(w,q):
    out=inY(w)
    for y1 in Yidx[1:]:
        if y1*q>w.max(): break
        out|=inY(w-q*y1)
    return out
allok=True
for q in primerange(L+1,787291):
    kmax=-(-(q-L)//2); Fmax=q*(184+kmax)+92*(L+1)
    v=np.arange(210,Fmax+1,210,dtype=np.int64); v=v[np.gcd(v//210,42)==1]
    hol=v[~inS(v,q)]
    rs=np.array(list(primerange(q+1,q+L+1)),dtype=np.int64)
    bad=0
    for vv in hol:
        cov=np.zeros(len(rs),bool)
        for y2 in Yidx[1:]:
            w=vv-rs*y2
            if (w<0).all(): break
            ok=w>=0
            c=np.zeros(len(rs),bool); c[ok]=inS(w[ok],q); cov|=c
        nb=int((~cov).sum()); bad+=nb
        if nb: print("  survivor v",int(vv),"for",nb,"r; e.g.",rs[~cov][:3].tolist())
    allok&=(bad==0)
    print(q,"Fmax",Fmax,"q-row holes ≡0 mod 210:",[int(x) for x in hol],"r tested",len(rs),"uncovered (r,v)",bad,flush=True)
print("ALL COVERED" if allok else "SOME SURVIVE")
