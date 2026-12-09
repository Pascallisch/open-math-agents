"""Planner + executor for open pairs at admissible b>=16 (b<=40): remaining boxes = run_U_b{b}.json skipped_boxes.
Per box: UV model cost (uvbox.plan) and q-sieve estimate 1.6e-11*W_q s (numba v2, primes<=400 moduli). Run cheapest-first
(box by box, either method) until the time budget; a pair is CLOSED when all its remaining boxes are done with 0 hits."""
import sys, json, time, math, sympy
sys.path.insert(0,'../crt')
from uvbox import C, box, plan
from uvsieve import uv_scan
from qsieve import adm
from fastq2 import scan_fast2
BUDGET=float(sys.argv[1]); OUT=sys.argv[2]
bs=[16,18,21,22,24,25,28,30,33,34,36,37,40]
d=json.load(open('../local2/scan.json'))
QM=[]
for p in sympy.primerange(2,400):
    k=1
    while p**(k+1)<=450: k+=1
    QM.append(p**k)
items=[]; pairs={}
t=time.time()
for b in bs:
    U=json.load(open('../kdiv/run_U_b%d.json'%b))
    for pr in d[str(b)]['open']:
        sk=[x for x in U if x['pair']==pr][0]['skipped_boxes']; pairs[(b,tuple(pr))]=set(sk)
        for K in sk:
            bx=box(b,pr[0],pr[1],K)
            if bx is None or bx.get('empty'): items.append((0,'empty',b,tuple(pr),K,None,None)); continue
            uv=plan(b,pr[0],pr[1],bx); wq=bx['hi']-bx['lo']+1; qs=1.6e-11*wq+0.05
            if uv and uv[0]<qs: items.append((uv[0],'uv',b,tuple(pr),K,bx,uv[1]))
            else: items.append((qs,'q',b,tuple(pr),K,bx,None))
items.sort(key=lambda x:x[0])
print('planned',len(items),'boxes over',len(pairs),'pairs in %.0fs; est total %.0f core-h'%(time.time()-t,sum(x[0] for x in items)/3600),flush=True)
json.dump([[x[0],x[1],x[2],list(x[3]),x[4]] for x in items],open('plan_mid.json','w'))
tabs={}; done={k:set() for k in pairs}; t0=time.time(); f=open(OUT,'w')
for est,meth,b,pr,K,bx,mods in items:
    if time.time()-t0+est>BUDGET: continue
    A,s,D,_=C(b); t=time.time()
    if meth=='empty': h=[]
    elif meth=='uv': h=uv_scan(A,s,D,pr[0],pr[1],6,bx['U0'],bx['U1'],bx['kmax'],mods)
    else:
        if (b,pr) not in tabs: tabs[(b,pr)]=[(m,adm(A,s,6,pr[0],pr[1],m)) for m in QM]
        r=scan_fast2(A,s,D,pr[0],pr[1],6,bx['lo'],bx['hi'],QM,stage1_frac=4,tabs=tabs[(b,pr)]); h=r[2] if isinstance(r[2],list) else []
    if h: print('HIT',b,pr,K,h,flush=True)
    else: done[(b,pr)].add(K)
    f.write(json.dumps(dict(b=b,pair=list(pr),K=K,method=meth,est=round(est,2),sec=round(time.time()-t,2),hits=h))+'\n'); f.flush()
closed=[k for k,v in pairs.items() if v<=done[k]]
rem={'%d:%s'%(k[0],k[1]):sorted(v-done[k]) for k,v in pairs.items() if not v<=done[k]}
json.dump(dict(closed=[[k[0],list(k[1])] for k in closed],remaining=rem),open(OUT.replace('.jsonl','_summary.json'),'w'))
print('elapsed %.0fs; boxes done %d; pairs CLOSED %d: %s'%(time.time()-t0,sum(map(len,done.values())),len(closed),closed),flush=True)
