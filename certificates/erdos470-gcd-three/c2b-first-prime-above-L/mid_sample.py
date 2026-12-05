# q in (787290, 846628]: admissible holes (E=210e, gcd(e,42)=1) of P(Cqr) below Fmax outside (s,q+92), after the r-row
import numpy as np, sys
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
for q in map(int,sys.argv[1:]):
    kmax=-(-(q-L)//2); Fmax=q*(184+kmax)+92*(L+1)
    v=np.arange(210,Fmax+1,210,dtype=np.int64); v=v[np.gcd(v//210,42)==1]
    hol=v[~inS(v,q)]
    other=hol[~((hol>s)&(hol<q+92))]
    ms=sorted(set((other//q).tolist()))
    rs=np.array(list(primerange(q+1,q+L+1)),dtype=np.int64)
    surv_pairs=0; rbad=0; vmin=None
    for vv in other:
        cov=np.zeros(len(rs),bool)
        for y2 in Yidx[1:]:
            w=vv-rs*y2
            if (w<0).all(): break
            ok=w>=0
            c=np.zeros(len(rs),bool); c[ok]=inS(w[ok],q); cov|=c
        n=int((~cov).sum()); surv_pairs+=n
        if n and vmin is None: vmin=int(vv)
    fb=int(((hol>s)&(hol<q+92)).sum())
    print(q,"firstband_admissible",fb,"other_holes_q",len(other),"blocks m",ms,"surviving (r,v) pairs",surv_pairs,"min v",vmin,"of",len(rs),"r",flush=True)
