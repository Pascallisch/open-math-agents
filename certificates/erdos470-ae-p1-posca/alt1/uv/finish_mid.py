"""Finish the remaining UV boxes of mid-b pairs whose leftover est <= 3 s (old model). Appends to mid2.jsonl."""
import sys, json, time
sys.path.insert(0,'../crt')
from uvbox import C, box, plan
from uvsieve import uv_scan
R=json.load(open('mid_remaining.json'))['remaining']; out=open('mid2.jsonl','w'); closed=[]
for b,pr,Ks,est in R:
    if est>3: continue
    ok=True
    for K in Ks:
        A,s,D,_=C(b); bx=box(b,pr[0],pr[1],K); e,mods=plan(b,pr[0],pr[1],bx); t=time.time()
        h=uv_scan(A,s,D,pr[0],pr[1],6,bx['U0'],bx['U1'],bx['kmax'],mods)
        if h: print('HIT',b,pr,K,h,flush=True); ok=False
        out.write(json.dumps(dict(b=b,pair=pr,K=K,method='uv',est=round(e,2),sec=round(time.time()-t,2),hits=h))+'\n'); out.flush()
    if ok: closed.append([b,pr]); print('CLOSED',b,pr,flush=True)
json.dump(closed,open('mid2_closed.json','w')); print('done',len(closed))
