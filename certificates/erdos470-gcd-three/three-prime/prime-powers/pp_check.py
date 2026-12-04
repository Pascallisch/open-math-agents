"""Claude Duet, E470-C1. Decide every case from pp2.py exactly by Lemma S: N semiperfect iff E in Y(c_E), where
c_E = 1155-part(primes<=E) * prime powers of N on primes <= E.  E in Y(c_E) is shown by a DFS witness (distinct
divisors of c_E summing to E), re-verified. A case with no witness within the node cap is listed as UNRESOLVED
(not as weird).  usage: python3 -I pp_check.py pp2_3.pkl [sample_every]"""
import sys, pickle, itertools, numpy as np
from multiprocessing import Pool
SL=300_000_000
def sig(p,e): return (p**(e+1)-1)//(p-1)
def divs_of(pf):
    ds=[1]
    for p,e in pf: ds=[d*p**k for d in ds for k in range(e+1)]
    return sorted(ds,reverse=True)
CORE=[(3,1),(5,1),(7,1),(11,1)]
import bisect
sys.setrecursionlimit(20000)
def find(E,ds,cap=300000):
    suf=list(itertools.accumulate(reversed(ds)))[::-1]+[0]
    neg=[-x for x in ds]
    out=[]; nodes=[0]
    def go(i,rem):
        nodes[0]+=1
        if rem==0: return True
        i=max(i,bisect.bisect_left(neg,-rem))     # first index with ds[i] <= rem
        if nodes[0]>cap or i>=len(ds) or suf[i]<rem: return False
        if True:
            out.append(ds[i])
            if go(i+1,rem-ds[i]): return True
            out.pop()
        return go(i+1,rem)
    return out if go(0,E) else None
def decide(pf):        # pf: full factorisation of N; returns (class, ok)
    N=1; S=1
    for p,e in pf: N*=p**e; S*=sig(p,e)
    E=S-2*N; assert 0<E<N, (pf,E)
    cpf=[(p,e) for p,e in pf if p<=E]
    ds=divs_of(cpf); cE=1
    for p,e in cpf: cE*=p**e
    if cE==N: ds=ds[1:]          # proper divisors only
    w=find(E,ds)
    ok= w is not None and sum(w)==E and len(set(w))==len(w) and all(cE%d==0 and d<N for d in w)
    cls=sum(1 for p,e in pf if p>11 and p<=E)
    return cls,ok,E
def work(item):
    kind,data,step=item
    res={"cases":0,"ok":0,"unres":[],"cls":[0,0,0,0]}
    if kind=="band":
        q1,a,q2,b,q3,c=data; cl,ok,E=decide(CORE+[(q1,a),(q2,b),(q3,c)])
        res["cases"]=1; res["ok"]+=ok; res["cls"][cl]+=1
        if not ok: res["unres"].append(data)
        return res
    q1,a,q2,b,i0,i1=data
    H2=1155*q1**a*q2**b; S2=2304*sig(q1,a)*sig(q2,b); d2=2*H2-S2
    thr=int(np.searchsorted(PR,S2//(d2+1)+1))      # from here on E < q3 (c_E is a proper prefix)
    full_from=max(i0,thr-50)
    idx=list(range(i0,full_from,step))+list(range(full_from,i1))
    for i in idx:
        q3=int(PR[i]); cl,ok,E=decide(CORE+[(q1,a),(q2,b),(q3,1)])
        res["cases"]+=1; res["ok"]+=ok; res["cls"][cl]+=1
        if not ok: res["unres"].append((q1,a,q2,b,q3,1))
    return res
def init():
    global PR
    from math import isqrt
    sv=np.ones(SL+1,bool); sv[:2]=False
    for i in range(2,isqrt(SL)+1):
        if sv[i]: sv[i*i::i]=False
    PR=np.flatnonzero(sv); PR=PR[PR>11]
if __name__=="__main__":
    c1,band=pickle.load(open(sys.argv[1],"rb")); step=int(sys.argv[2]) if len(sys.argv)>2 else 1
    items=[("band",x,1) for x in band]+[("c1",x,step) for x in c1]
    tot={"cases":0,"ok":0,"unres":[],"cls":[0,0,0,0]}
    with Pool(4,initializer=init) as pool:
        for r in pool.imap_unordered(work,items,chunksize=16):
            tot["cases"]+=r["cases"]; tot["ok"]+=r["ok"]; tot["unres"]+=r["unres"]
            tot["cls"]=[x+y for x,y in zip(tot["cls"],r["cls"])]
    print("step",step,"cases decided:",tot["cases"],"semiperfect with verified witness:",tot["ok"],
          "unresolved:",len(tot["unres"]))
    print("by number of outside primes <= E (c_E size):",tot["cls"])
    print("unresolved sample:",tot["unres"][:20])
    pickle.dump(tot["unres"],open("unres_%d.pkl"%step,"wb"))
