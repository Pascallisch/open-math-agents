# Exceptions for primes 787123 < q <= 787290: all (q,r,v) with admissible v<=Fmax missing from P(Cqr);
# then, for each, the primes p in (q, v], p != r, whose rows p*Y(C) do NOT fill v (third-prime test).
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
    if w.size==0: return out
    for y1 in Yidx[1:]:
        if y1*q>w.max(): break
        out|=inY(w-q*y1)
    return out
def inP(w,q,r):
    out=np.zeros(w.shape,bool); ok=w>=0; out[ok]=inS(w[ok],q)
    for y2 in Yidx[1:]:
        ww=w-r*y2
        if (ww<0).all(): break
        k=ww>=0; c=np.zeros(w.shape,bool); c[k]=inS(ww[k],q); out|=c
    return out
for q in primerange(787124,787291):
    kmax=-(-(q-L)//2); Fmax=q*(184+kmax)+92*(L+1)
    v=np.arange(210,Fmax+1,210,dtype=np.int64); v=v[np.gcd(v//210,42)==1]
    hol=v[~inS(v,q)]
    rs=np.array(list(primerange(q+1,q+L+1)),dtype=np.int64)
    for vv in hol:
        cov=np.zeros(len(rs),bool)
        for y2 in Yidx[1:]:
            w=vv-rs*y2
            if (w<0).all(): break
            ok=w>=0; c=np.zeros(len(rs),bool); c[ok]=inS(w[ok],q); cov|=c
        bad=rs[~cov]
        if len(bad)==0: continue
        if len(bad)>100:
            print(q,"v",int(vv),"uncovered for",len(bad),"of",len(rs),"r (v-q =",int(vv-q),")",flush=True); continue
        for r in bad:
            ps=np.array([p for p in primerange(q+1,int(vv)+1) if p!=r],dtype=np.int64)
            cov3=np.zeros(len(ps),bool)
            for y3 in Yidx[1:]:
                w=vv-ps*y3
                if (w<0).all(): break
                k=w>=0; c=np.zeros(len(ps),bool); c[k]=inP(w[k],q,int(r)); cov3|=c
            print(q,int(r),"v",int(vv),"third primes in (q,v] that fail:",int((~cov3).sum()),"of",len(ps),flush=True)
