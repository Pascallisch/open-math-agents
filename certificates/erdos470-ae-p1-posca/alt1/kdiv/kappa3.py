"""Box-wise two-role kappa + exact m-bound (all exact integers/rationals).
Per dyadic q-box [lo,hi] (q smaller prime, exp es; R larger, exp eb; R >= q):
  R = floor(rho_es(q))+1 with rho_es(q) = s sigma(q^es)/E_es(q) decreasing in q  =>  R in [Rlo,Rhi],
     Rlo = max(lo, floor(rho(hi))+1), Rhi = floor(rho(lo))+1.
  m-bound (Lemma R, m>=1, d=6):  sigma(R^{eb-1}) <= E_es(q)-6 <= E_es(hi)-6.  Box empty if sigma(Rlo^{eb-1}) > E_es(hi)-6.
  Symmetric (role 2, Lemma R with roles swapped, m'>=1): sigma(q^{es-1}) <= E_eb(R)-6; R >= Rlo2 := least R with E_eb(R) >= sigma(lo^{es-1})+6 (monotone).
  Also Rhi capped: sigma(R^{eb-1}) <= E_es(hi)-6.
  kap1 = L(hi)/sigma(Rlo^{eb-1}) + 2As/(L(lo) lo^{es-1});  kap2 = L(Rhi)/sigma(lo^{es-1}) + 2As/(L(Rlo) Rlo^{eb-1})."""
import sys, json; sys.path.insert(0,'.')
from kdiv import *; from kappa2 import boxes
from math import log2
def iroot_le(f, lo, hi):   # largest R in [lo,hi] with f(R) true (f monotone true->false), or lo-1
    if not f(lo): return lo-1
    while lo<hi:
        mid=(lo+hi+1)//2
        if f(mid): lo=mid
        else: hi=mid-1
    return lo
def box_bounds(b,es,eb,K0,verbose=False):
    A,s,D,p1,qmax,L=setup(b); res=[]
    for K,lo,hi in boxes(b):
        Ehi=E(D,s,hi,es)
        if Ehi<=6: res.append((K,'m:E<=6')); continue
        Rlo=max(lo,(s*S(hi,es))//Ehi+1)
        Elo=E(D,s,lo,es); Rhi=(s*S(lo,es))//Elo+1 if Elo>0 else 10**400
        cap=iroot_le(lambda R: S(R,eb-1)<=Ehi-6, 2, max(Rhi,3)) if eb>1 else Rhi
        Rhi=min(Rhi,cap)
        if Rlo>Rhi: res.append((K,'m-bound empty')); continue
        k1=Fr(int(L(hi)),int(S(Rlo,eb-1)))+Fr(int(2*A*s),int(L(lo)*lo**(es-1)))
        k2=Fr(int(L(Rhi)),int(S(lo,es-1)))+Fr(int(2*A*s),int(L(Rlo)*Rlo**(eb-1)))
        res.append((K,int(lo),int(hi),int(Rlo),int(Rhi),k1,k2))
    return res
if __name__=='__main__':
    b=int(sys.argv[1]); K0=int(sys.argv[2])
    left=[tuple(x) for x in json.loads([l for l in open('run_all.jsonl') if json.loads(l)['b']==b][0])['pairs_left_small_prime_exp_es_big_eb']]
    out=[]
    for es,eb in left:
        bb=box_bounds(b,es,eb,K0)
        live=[x for x in bb if len(x)>2]
        bad=[x for x in live if min(x[5],x[6])>K0+1]
        need2=[x[:5] for x in live if x[5]>K0+1 and x[6]<=K0+1]
        w=max((log2(min(x[5],x[6])),x[0]) for x in live) if live else None
        out.append(dict(pair=[es,eb],live_boxes=len(live),bad_boxes=[x[0] for x in bad],need_role2=need2,worst=w))
        print(es,eb,'live',len(live),'bad',[x[0] for x in bad][:12],'role2',len(need2),'worst log2 kappa,K',w)
    json.dump(dict(b=b,K0=K0,pairs=out),open('kappa3_b%d.json'%b,'w'))
