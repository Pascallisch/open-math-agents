"""(2,3),(3,2) b=1: per uncovered box, log2 κ = log2 min(κ1,κ2) from kdiv/boxk.box_one, and the density of admissible k-classes:
k = qs - L(q)(R-1) ≡ 2A(q+R-1) - D qR (mod m) over (q,R) unit solutions of F≡0 mod m. Greedy CRT sieve on k with product <= κ."""
import sys, json, math, numpy as np
sys.path.insert(0,'../kdiv'); sys.path.insert(0,'../local2')
from boxk import box_one
from scan import core, primes, pwv, sgv
from math import gcd
A,s,D,fac=core(1)
U=json.load(open('../replay/UNCOVERED_b1.json'))['uncovered']
def kclasses(a,c,m):
    r=np.arange(m,dtype=np.int64); un=np.array([gcd(int(t),m)==1 for t in r]); r=r[un]
    F=(np.outer((2*A%m)*pwv(r,a,m)%m,pwv(r,c,m))%m - np.outer((s%m)*sgv(r,a,m)%m,sgv(r,c,m))%m - 6)%m
    i,j=np.nonzero(F==0); q=r[i]; R=r[j]
    k=((2*A%m)*((q+R-1)%m)%m - (D%m)*(q*R%m)%m)%m
    return len(set(k.tolist()))/m
mods=[]
for p in primes(1200):
    if D%p==0: continue
    k=1
    while p**(k+1)<=1300: k+=1
    mods.append(p**k)
out={}
for a,c in [(2,3),(3,2)]:
    rk=sorted([(m,kclasses(a,c,m)) for m in mods],key=lambda t: math.log(t[1])/math.log(t[0]))
    print((a,c),'best k-ratios:',[(m,round(x,3)) for m,x in rk[:8]],'log2 Π all %.1f'%sum(math.log2(x) for _,x in rk))
    rows=[]
    for bx in U[str([a,c])]:
        K=bx['K']; lo,hi=bx['q']
        b=box_one(A,s,D,a,c,6,K,lo,hi); kap=min(b[5],b[6]); lk=math.log2(kap)
        M=0.0; dl=0.0
        for m,x in rk:
            if M+math.log2(m)<=lk: M+=math.log2(m); dl+=math.log2(x)
        rows.append(dict(K=K,log2kappa=round(lk,1),log2_k_survivors=round(lk+dl,1),log2_D=round(math.log2(D),1),costs=bx['log2_cost']))
        print('  K',K,'log2κ %.1f'%lk,'k-survivors 2^%.1f'%(lk+dl),'(direct 2^%s, U 2^%s)'%(bx['log2_cost']['DIRECT'],bx['log2_cost']['U']),flush=True)
    out[str((a,c))]=rows
json.dump(out,open('kappa_k.json','w'))
