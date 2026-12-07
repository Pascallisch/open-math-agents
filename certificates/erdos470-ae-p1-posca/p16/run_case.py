"""AE-P16: certified coverage of r in [rmin, rmax] for divisors x=d r - C of K (both terminals r<=s)."""
import sys, time, json
from cases import *
from hg import hg_interval
name=sys.argv[1]; BF=int(sys.argv[2]) if len(sys.argv)>2 else 2*10**6
c=case(name); K=int(c['K']);
import os
PL=os.environ.get('PLANT')
d=int(c['d']); C=int(c['C']); rmin=int(c['rmin']); rmax=int(c['rmax'])
if PL:
    import random; random.seed(int(PL)); frac=[0.0,1e-25,0.3,0.999][int(PL)%4]
    r0=rmin+2*10**6+int((rmax-rmin-2*10**6)*frac)+random.randrange(1000)
    x0=d*r0-C; y0=K//x0+random.randrange(10**20)
    from math import gcd as _g
    while _g(y0,d)!=1: y0+=1
    K=x0*y0; name=name+'_plant'+PL; print('PLANT r0',r0,flush=True)
log=open(f'{name}_intervals.jsonl','w')
t0=time.time()
# 1. brute force
hits=[]; r=rmin; end=min(rmax,rmin+BF-1)
x=d*r-C
while r<=end:
    if K%x==0: hits.append(r)
    r+=1; x+=d
log.write(json.dumps(dict(kind='brute',r_lo=rmin,r_hi=end,hits=hits))+"\n"); log.flush()
print(name,'brute',rmin,end,'hits',hits,round(time.time()-t0,1),'s',flush=True)
# 2. certified lattice intervals
r_lo=end+1; ninterval=0
w=10**6; m=8
while r_lo<=rmax:
    best=None
    while True:
        r_hi=min(rmax,r_lo+w-1)
        B=d*r_lo-C
        res,info=hg_interval(K,d,C,r_lo,r_hi,B,m,m)
        if res is None:
            if best is not None: break
            # shrink or raise m
            if m<24: m+=4; continue
            w=max(1,w//4); continue
        best=(r_hi,res,info,m)
        if r_hi==rmax: break
        w*=2
    r_hi,res,info,mm=best
    ninterval+=1; hits+=res
    log.write(json.dumps(dict(kind='hg',r_lo=r_lo,r_hi=r_hi,m=mm,n=info['n'],X=info['X'],roots=info['roots'],hits=res))+"\n"); log.flush()
    print(f'{name} int{ninterval} r[{r_lo:.3e},{r_hi:.3e}] frac={(r_hi-rmin)/(rmax-rmin):.4f} m={mm} n={info["n"]} hits={res} {time.time()-t0:.0f}s',flush=True)
    w=max(10**6,r_hi-r_lo+1); r_lo=r_hi+1
    if m>8: m-=4
print(name,'DONE intervals',ninterval,'hits',hits,'secs',round(time.time()-t0,1),flush=True)
