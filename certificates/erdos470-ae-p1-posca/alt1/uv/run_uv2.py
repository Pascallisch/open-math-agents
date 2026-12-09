"""usage: run_uv2.py b a,c K1,K2,... [cap_seconds]  -- Lemma UV per box with model-chosen moduli; stops (and reports) once cumulative
model+elapsed would exceed cap."""
import sys, json, time
from uvbox import C, box, plan
from uvsieve import uv_scan
b=int(sys.argv[1]); a,c=(int(x) for x in sys.argv[2].split(',')); Ks=[int(x) for x in sys.argv[3].split(',')]
cap=float(sys.argv[4]) if len(sys.argv)>4 else 1e18
A,s,D,_=C(b); t0=time.time()
for K in Ks:
    bx=box(b,a,c,K)
    if bx is None or bx.get('empty'): print(json.dumps(dict(b=b,pair=[a,c],K=K,status='empty-box')),flush=True); continue
    est,mods=plan(b,a,c,bx)
    if time.time()-t0+est>cap: print(json.dumps(dict(b=b,pair=[a,c],K=K,status='SKIPPED_CAP',est_sec=round(est,1))),flush=True); continue
    st={}; t=time.time()
    h=uv_scan(A,s,D,a,c,6,bx['U0'],bx['U1'],bx['kmax'],mods,stats=st)
    print(json.dumps(dict(b=b,pair=[a,c],K=K,status='done',hits=h,est_sec=round(est,1),sec=round(time.time()-t,1),mods=mods,**st)),flush=True)
