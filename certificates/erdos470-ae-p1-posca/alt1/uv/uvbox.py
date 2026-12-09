"""Box parameters and Lemma UV cost model for any (b, pair, K). Boxes: kdiv/boxk.boxes_gen; bounds: box_one (Lemma K2) -> q,R ranges, kmax.
Model: T(mods) = ρ_M (t_c M + t_h W_u κ'/M), ρ_M = Π|S_m|/m, κ' = kmax/D; requires kmax < D M. Pick the best prefix of MODS."""
import sys, math, json
sys.path.insert(0,'../local2'); sys.path.insert(0,'../kdiv')
from scan import core
from boxk import box_one, boxes_gen, cdiv
from uvsets import Sm
import sympy
TC,TH=10.2e-6,3.6e-6
MODS=[3,4,5,7,11,13,17,19,23,29,31]
_core={}
def C(b):
    if b not in _core:
        A,s,D,_=core(b); p1=int(sympy.nextprime(s//D)); qmax=2*s//D+2
        _core[b]=(A,s,D,{K:(lo,hi) for K,lo,hi in boxes_gen(A,s,D,p1,qmax)})
    return _core[b]
_rho={}
def rho_list(b,a,c):
    key=(b,a,c)
    if key not in _rho:
        A,s,D,_=C(b); r=[]; acc=1.0
        for m in MODS: acc*=len(Sm(A,s,6,a,c,m))/m; r.append(acc)
        _rho[key]=r
    return _rho[key]
def box(b,a,c,K):
    A,s,D,BX=C(b)
    if K not in BX: return None
    lo,hi=BX[K]; bb=box_one(A,s,D,a,c,6,K,lo,hi)
    if len(bb)<7: return dict(empty=True)
    _,lo,hi,Rlo,Rhi,k1,k2=bb; kap=min(k1,k2); kmax=cdiv(kap.numerator,kap.denominator)-1
    if kmax<1: return dict(empty=True)
    return dict(lo=lo,hi=hi,Rlo=Rlo,Rhi=Rhi,kmax=kmax,U0=lo+Rlo-1,U1=hi+Rhi-1,D=D)
def plan(b,a,c,bx):
    W=bx['U1']-bx['U0']+1; kp=bx['kmax']/bx['D']; best=None; M=1
    rl=rho_list(b,a,c)
    for i,m in enumerate(MODS):
        M*=m
        if i<2 or bx['kmax']>=bx['D']*M: continue
        T=rl[i]*(TC*M+TH*W*kp/M)
        if best is None or T<best[0]: best=(T,MODS[:i+1])
    return best   # (seconds, mods)
