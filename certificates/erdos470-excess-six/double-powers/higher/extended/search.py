"""Extend the higher-rank search through 1999 with at least one selected prime above 997."""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import fcntl
import json
import os
import subprocess
import sys

root=Path(__file__).resolve().parent
previous=root.parent/'search.py'
api=run_path(str(previous))
B0,V0,core,check,atomic=(api[k] for k in ('B0','V0','core','check','atomic'))
# The previous function writes an integral candidate to the shared parent alert.
alert=previous.parent/'ALERT.json'
ps=[p for p in range(113,2000) if p%3==1 and p%7!=6 and V0%p and gcd(p+1,B0)==1
    and all(p%v for v in range(2,isqrt(p)+1))]
plan=sha256(previous.read_bytes()+Path(__file__).read_bytes()+repr(ps).encode()).hexdigest()
def now():return datetime.now(timezone.utc).isoformat()
def run():
    if alert.exists() or (root/'STOP').exists():return
    with (root/'worker.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        os.nice(8)
        assert (49,5,0) in api['terminal'](7,27,40,2,450)
        for i,p in enumerate(ps):
            if alert.exists() or (root/'STOP').exists():return
            out=root/f'first-{p}.json'
            if out.exists():
                assert json.loads(out.read_text())['plan']==plan
                continue
            ct=Counter()
            atomic(root/'state.json',dict(phase='checking',first=p,at=now(),plan=plan))
            def visit(B,V,fs,choices):
                size=len(fs)-len(core)
                if size in (3,4,5) and fs[-1]>997:
                    check(B,V,fs,len(fs)+1,ct)
                if size==5:return
                for j,q in enumerate(choices):
                    later=[v for v in choices[j+1:] if (v+1)%q]
                    visit(B*q,V*(q+1),fs+(q,),later)
            visit(B0*p,V0*(p+1),core+(p,),[v for v in ps[i+1:] if (v+1)%p])
            atomic(out,dict(plan=plan,first=p,counts=dict(ct),at=now()))
        atomic(root/'state.json',dict(phase='finished',first_choices=len(ps),at=now(),plan=plan))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    if sys.argv[1:]==['--run']:run()
    elif sys.argv[1:]==['--ensure']:
        if alert.exists() or (root/'STOP').exists():raise SystemExit('Inspect saved state first.')
        if (root/'state.json').exists() and json.loads((root/'state.json').read_text()).get('phase')=='finished':
            print('Extension complete.');raise SystemExit
        with (root/'worker.lock').open('a') as lock:
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:print('Existing arithmetic process.');raise SystemExit
        with (root/'run.log').open('a') as log:
            p=subprocess.Popen([sys.executable,'-BI',str(Path(__file__).resolve()),'--run'],stdin=subprocess.DEVNULL,
                               stdout=log,stderr=log,start_new_session=True)
        print('Started numerical extension',p.pid,'first choices',len(ps))
    else:raise SystemExit('Use --ensure or --run.')
