"""(2,2) at b=1: Coron certificates for dyadic boxes delta' in [2^K, 2^{K+1}), K=23..56 (pilot covers delta' <= 1.5e7).
Adaptive lattice parameter: start at predicted-1 (fink), step up to predicted+1.  4 workers, nice 19.
Global CPU cap: stop launching when cumulative worker CPU > 7200 s.  Output run22.jsonl (append)."""
import json, sys, time, os, subprocess
from concurrent.futures import ThreadPoolExecutor
from fink import slack
rows={r['k']:r for r in (json.loads(l) for l in open('feas.jsonl')) if tuple(r['exps'])==(2,2)}
def pred(K):
    r=rows[K]
    for k in range(1,60):
        if slack(r['log2X'],r['log2Y'],r['log2W'],2,2,k)[0]>0: return k
used=[0.0]; CAP=7200
def work(K):
    p=pred(K); out=None
    for k in range(max(1,p-1),p+2):
        if used[0]>CAP: return dict(K=K,status='skipped_cap')
        t=time.time()
        res=subprocess.run(['nice','-n','19','/workspace/erdos470-grok-scratch/venv/bin/python','box.py','2','2',str(K),str(k),str(k)],capture_output=True,text=True,timeout=3600)
        el=time.time()-t; used[0]+=el
        line=[l for l in res.stdout.splitlines() if l.startswith('{')]
        out=json.loads(line[-1]) if line else dict(status='error',stderr=res.stderr[-500:])
        out['K']=K; out['wall']=round(el,1)
        with open('run22.jsonl','a') as f: f.write(json.dumps(out)+'\n')
        if out.get('status')=='ok': return out
    return out
Ks=[K for K in range(56,22,-1) if K in rows]   # expensive first
with ThreadPoolExecutor(4) as ex: res=list(ex.map(work,Ks))
print('done; cpu used',round(used[0]),'s'); print(json.dumps([(r.get('K'),r.get('status'),r.get('roots')) for r in res]))
