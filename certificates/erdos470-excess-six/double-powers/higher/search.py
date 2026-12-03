"""Look for an odd weird witness with two repeated powers and an unbounded final prime."""
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations
from math import gcd, isqrt, prod
from pathlib import Path
import fcntl
import json
import os
import subprocess
import sys

root = Path(__file__).resolve().parent
core = (31, 37, 43, 67, 79, 103, 109)
B0, V0 = prod(core), prod(p+1 for p in core)
pool = [p for p in range(113, 998) if p % 3 == 1 and p % 7 != 6 and V0 % p and gcd(p+1, B0) == 1
        and all(p % j for j in range(2, isqrt(p)+1))]
boundaries = tuple(pool)
plan = sha256((Path(__file__).read_text()+repr(pool)).encode()).hexdigest()


def atomic(path, item):
    tmp = path.with_suffix('.tmp')
    tmp.write_text(json.dumps(item, indent=2)+'\n')
    tmp.replace(path)


def iterpowers(t, bmin, top):
    v, step = (9, 3) if t == 3 else (7**bmin, 7**9)
    while v <= top:
        yield v
        v *= step


def terminal(t, m, s, b0, E=6):
    D = t*s-2*(t-1)*m
    assert D
    K = (t-1)*(2*m*s-E*D)
    top = (s-1)//D if D > 0 else (K-s)//(-D)
    for z in iterpowers(t, b0, top):
        q, rem = divmod(t*s*z-s-E*(t-1), s-D*z)
        yield z,q,rem


def check(B,V,fs,k,ct):
    C=21*V-24*B
    if C <= 0:
        ct['outside_positive_limiting_prefix'] += 1
        return
    ct['positive_prefixes'] += 1
    bmin=2 if k % 2 else 5
    for t,z,limit in ((3,7,14*V//C),(7,3,6*V//C)):
        for x in iterpowers(t,bmin,limit):
            st=(t*x-1)//(t-1)
            if gcd(st,B)!=1 or (t==3 and st%7==0):
                continue
            h,s=x*B,st*V
            for y,q,rem in terminal(z,h,s,bmin):
                # Both small exponents may satisfy both halves of the disjunction.
                if t==7 and y<=14*V//C:
                    continue
                ct['exact_quotients'] += 1
                if rem or q<=fs[-1]:
                    continue
                ct['integral_terminals'] += 1
                if q%3!=1 or q%7==6 or V%q==0 or gcd(q+1,B)!=1:
                    continue
                X,Y=(x,y) if t==3 else (y,x)
                n=X*Y*B*q
                sigma=((3*X-1)//2)*((7*Y-1)//6)*V*(q+1)
                assert sigma==2*n+6
                atomic(root/'ALERT.json',{'plan':plan,'primes_to_check':fs+(q,), 'X':str(X),'Y':str(Y),
                       'integer':str(n),'formal_sigma_if_q_prime':str(sigma),'requires':'deterministic proof that q is prime'})
                raise SystemExit('Check integral candidate before resuming.')


def run():
    if (root/'ALERT.json').exists() or (root/'STOP').exists():return
    with (root/'worker.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        os.nice(7)
        assert (49,5,0) in terminal(7,27,40,2,450)
        for i,p in enumerate(boundaries):
            saved=root/f'first-{p}.json'
            if saved.exists():
                assert json.loads(saved.read_text())['plan']==plan
                continue
            if (root/'ALERT.json').exists() or (root/'STOP').exists():return
            stamp=lambda:datetime.now(timezone.utc).isoformat()
            atomic(root/'state.json',{'phase':'checking','first':p,'plan':plan,'at':stamp()})
            tally=Counter()
            for k in (11,12,13):
                remaining=k-len(core)-2
                for rest in combinations(pool[i+1:],remaining):
                    fs=core+(p,)+rest
                    B=prod(fs);V=prod(t+1 for t in fs)
                    if gcd(B,V)==1:
                        check(B,V,fs,k,tally)
            atomic(saved,{'plan':plan,'first':p,'counts':dict(tally),'at':stamp()})
        atomic(root/'state.json',{'phase':'finished','plan':plan,'first_choices':len(boundaries),'at':stamp()})


if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    if sys.argv[1:]==['--run']:run()
    elif sys.argv[1:]==['--ensure']:
        if (root/'ALERT.json').exists() or (root/'STOP').exists():raise SystemExit('Inspect the saved state.')
        if (root/'state.json').exists() and json.loads((root/'state.json').read_text()).get('phase')=='finished':
            print('The chosen prefix family is complete.');raise SystemExit
        with (root/'worker.lock').open('a') as lock:
            try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
            except BlockingIOError:print('Existing numeric worker.');raise SystemExit
        with (root/'run.log').open('a') as log:
            pr=subprocess.Popen([sys.executable,'-BI',str(Path(__file__).resolve()),'--run'],stdout=log,stderr=log,
                                stdin=subprocess.DEVNULL,start_new_session=True)
        print('Numeric process',pr.pid,'with',len(boundaries),'first choices')
    else:raise SystemExit('Use --ensure or --run.')
