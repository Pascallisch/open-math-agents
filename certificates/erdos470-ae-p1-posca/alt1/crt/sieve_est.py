"""(2,3),(3,2) at b=1: density of admissible q-classes mod small moduli (a q-class is admissible mod m iff some unit R mod m gives F≡0),
same for R-classes and u=q+R-1 classes. Greedy CRT sieve estimate per box K: choose pairwise-coprime prime-power moduli (best
log(1/ratio)/log m first) with product M<=2^K; survivors ≈ 2^K * Π ratio (each CRT class hits the box <= once). Compare with DIRECT cost."""
import sys, json, math, numpy as np
sys.path.insert(0,'../local2'); from scan import core, gen_obs, primes, pwv, sgv
from math import gcd
A,s,D,fac=core(1)
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
def classes(a,c,m):
    r=np.arange(m,dtype=np.int64); un=np.array([gcd(int(t),m)==1 for t in r]); r=r[un]
    F=(np.outer((2*A%m)*pwv(r,a,m)%m,pwv(r,c,m))%m - np.outer((s%m)*sgv(r,a,m)%m,sgv(r,c,m))%m - 6)%m
    ok=(F==0)
    qa=ok.any(1).sum(); Ra=ok.any(0).sum()
    us=set(((r[i]+r[j]-1)%m) for i,j in zip(*np.nonzero(ok)))
    return int(qa),int(Ra),len(us),len(r)
mods=[]
for p in primes(2000):
    k=1
    while p**(k+1)<=2200: k+=1
    mods.append(p**k)   # highest prime power <=2200 (subsumes lower powers)
out={}
for a,c in [(2,3),(3,2)]:
    rows=[]
    for m in mods:
        qa,Ra,ua,nu=classes(a,c,m); rows.append((m,qa/nu,Ra/nu,ua/m))
    lq=sum(math.log2(r[1]) for r in rows); lR=sum(math.log2(r[2]) for r in rows); lu=sum(math.log2(r[3]) for r in rows)
    srt=sorted(rows,key=lambda r: math.log(r[1])/math.log(r[0]))
    boxes=U[str([a,c])]
    est=[]
    for bx in boxes:
        K=bx['K']; W=bx['q'][1]-bx['q'][0]+1; lw=math.log2(W); M=0.0; dl=0.0
        for m,rq,_,_ in srt:
            if M+math.log2(m)<=lw: M+=math.log2(m); dl+=math.log2(rq)
        est.append(dict(K=K,log2W=round(lw,1),log2_survivors=round(lw+dl,1),log2_direct=bx['log2_cost'].get('DIRECT'),costs=bx['log2_cost']))
    tot=math.log2(sum(2**e['log2_survivors'] for e in est))
    out[str((a,c))]=dict(log2_density_q_all=lq,log2_density_R_all=lR,log2_density_u_all=lu,first=rows[:12],boxes=est,log2_total_survivors=tot)
    print((a,c),'log2 Πratio over',len(rows),'moduli: q %.1f R %.1f u %.1f'%(lq,lR,lu))
    print('  first ratios (m,q,R,u):',[(m,round(x,3),round(y,3),round(z,3)) for m,x,y,z in rows[:10]])
    for e in est[::4]+[est[-1]]: print('  K',e['K'],'log2W',e['log2W'],'survivors 2^%.1f'%e['log2_survivors'],'costs',e['costs'])
    print('  TOTAL survivors over boxes 2^%.1f'%tot, flush=True)
json.dump(out,open('sieve_est.json','w'),default=float)
