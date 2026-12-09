"""Generic box-wise bounds (exact).  See kappa3 docstring; d is the deficiency (6 for the real problem).
r = ceil(rho_es(q)), rho_es(q) = s sigma(q^es)/E_es(q)  [from d(r-1) = T - m r^c, 0 < m r^c < T, E>d]."""
from fractions import Fraction as Fr
import sys; sys.path.insert(0,'..'); sys.path.insert(0,'../../p27')
from alt1 import S,E
def cdiv(a,b): return -(-a//b)
def boxes_gen(A,s,D,p1,qmax):
    out=[]; K=-1
    while True:
        if K<0: lo,hi=p1,min(qmax,(2*A+D-1)//D)
        else: lo=max(p1,cdiv(2*A+(1<<K)*D,D)); hi=min(qmax,(2*A+(1<<(K+1))*D)//D)
        if K>=0 and cdiv(2*A+(1<<K)*D,D)>qmax: break
        if lo<=hi: out.append((K,lo,hi))
        K+=1
    return out
def box_one(A,s,D,es,eb,d,K,lo,hi,broken=False):
    L=lambda q: D*q-2*A
    if L(lo)<=0: return (K,'L<=0 box: not handled',lo,hi)   # caller must ensure lo>theta
    Ehi=E(D,s,hi,es); dd=0 if broken else d
    if Ehi<=d: return (K,'empty E<=d')
    Rlo=max(lo,cdiv(s*S(hi,es),Ehi))
    Elo=E(D,s,lo,es)
    Rhi=cdiv(s*S(lo,es),Elo) if Elo>d else None
    # cap from m-bound: sigma(R^{eb-1}) <= E_es(hi) - d
    lo_,hi_=2,(Rhi if Rhi else 1<<4000)
    if S(lo_,eb-1)>Ehi-dd: return (K,'empty m')
    while lo_<hi_:
        mid=(lo_+hi_+1)//2
        if S(mid,eb-1)<=Ehi-dd: lo_=mid
        else: hi_=mid-1
    Rhi=lo_ if Rhi is None else min(Rhi,lo_)
    if Rlo>Rhi: return (K,'empty m')
    k1=Fr(L(hi),S(Rlo,eb-1))+Fr(2*A*s,L(lo)*lo**(es-1))
    k2=Fr(L(Rhi),S(lo,es-1))+Fr(2*A*s,L(Rlo)*Rlo**(eb-1))
    return (K,lo,hi,Rlo,Rhi,k1,k2)
