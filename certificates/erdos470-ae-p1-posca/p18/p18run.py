"""Run the a-priori certified AE-P18 schedule (schedule_tau1e8_n24.json) unchanged at given floor t (a=1)."""
import sys, json, time
from seed import *
from gmpy2 import mpz, isqrt, is_prime
from hg import hg_interval
S=json.load(open('schedule_tau100000000_n24.json'))
A=104*S0; B=105*H0; fl=mpz(S['fl'])
def run(t):
    t=mpz(t); tau=int(t-fl); assert 1<=tau<=S['TAU']
    C=A*(t+1); D=B*t; d=D-C; K=C*D-157*d
    rmin=C//d+1; rmax=(C+isqrt(K))//d
    out=dict(t=int(t),tau=tau,t_prime=bool(is_prime(t,40)),rmin=int(rmin),rmax=int(rmax),brute=[],intervals=[],hits=[])
    T0=time.time()
    for r in (rmin,rmin+1):
        if r<=rmax and K%(d*r-C)==0: out['hits'].append(int(r))
        out['brute'].append(int(r))
    covered=rmin+1
    for iv in S['schedule']:
        r_lo=max(covered+1,(iv['B_lo']+C+d-1)//d); r_hi=min(rmax,(iv['B_hi']+C)//d)
        if r_lo>r_hi: continue
        assert r_lo==covered+1, ('gap',covered,r_lo)
        Bc=d*r_lo-C; assert Bc>=iv['B_lo']
        res,info=hg_interval(K,d,C,int(r_lo),int(r_hi),Bc,iv['m'],iv['n']-iv['m'])
        assert res is not None, ('certificate failed',iv)
        out['hits']+=res; out['intervals'].append(dict(r_lo=int(r_lo),r_hi=int(r_hi),m=iv['m'],n=info['n'],roots=info['roots'],log2_margin=info['log2_margin']))
        covered=r_hi
    out['complete']=bool(covered==rmax); out['secs']=round(time.time()-T0,1)
    return out
if __name__=='__main__':
    for t in sys.argv[1:]:
        o=run(int(t)); print(json.dumps(o),flush=True)
