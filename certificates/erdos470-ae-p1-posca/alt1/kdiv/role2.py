"""Role-2 (swapped Lemma S) certified cover for the boxes flagged in run_box.json:
 R in [Rlo,Rhi], k' in [1,K0]:  L(R) | N_k' = 2As - D k'  (HG cover, same tool as role 1), then exact test:
 q-1 = (R s - k')/L(R), q in [lo,hi], 2A q^es R^eb - s σ(q^es) σ(R^eb) = 6."""
import sys, json, time; sys.path.insert(0,'.')
from kdiv import *
from boxk import box_one
r=json.load(open('run_box.json')); out=[]
for b,v in r.items():
    for pair,bxs in v['role2'].items():
        es,eb=eval(pair); b=int(b); K0=v['K0']
        A,s,D,p1,qmax,L=setup(b); t0=time.time(); hits=[]; ncand=0
        for (K,lo,hi,Rlo,Rhi) in bxs:
            bx=box_one(int(A),int(s),int(D),es,eb,6,K,lo,hi); assert bx[6]<=K0+1
            for k in range(1,K0+1):
                N=2*A*s-D*k
                cands,info=hg_cover(N,D,A,Rlo,Rhi)
                for R in cands:
                    ncand+=1
                    if (R*s-k)%L(R): continue
                    q=(R*s-k)//L(R)+1
                    if lo<=q<=hi and 2*A*q**es*R**eb-s*S(q,es)*S(R,eb)==6: hits.append((int(q),int(R)))
        rec=dict(b=b,pair=[es,eb],boxes=bxs,K0=K0,candidates=ncand,hits=hits,sec=round(time.time()-t0,1))
        print(json.dumps(rec),flush=True); out.append(rec)
json.dump(out,open('role2.json','w'))
