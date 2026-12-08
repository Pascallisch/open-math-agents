"""Genuine odd P<=N0 with sigma(P)=2P-6 (physical d=6 cores without H), and the general-gap
construction screen on each (director's synthesis): consecutive subset sums alpha<beta of divisors,
need alpha<S/3, width w=beta-alpha > dS/(2S-alpha); then test for primes q,r with
max(q,(S(q+1)-beta q)/delta, S(q+1)/(delta+1)) < r < q(S-alpha)/delta, delta=6q-S>0."""
import numpy as np, json
from sympy import divisors, isprime, nextprime
N0=20_000_000
s=np.zeros(N0+1,dtype=np.int64)
for i in range(1,N0+1,2): s[i::2*i]+=i   # odd multiples of odd i only (P odd)
Ps=[P for P in range(1,N0+1,2) if s[P]==2*P-6]
print('odd P<=%d with sigma=2P-6:'%N0,Ps,flush=True)
res=[]
for P in Ps:
    S=2*P-6; ds=divisors(P); b=1
    for x in ds: b|=b<<x
    sums=[i for i in range(S+1) if (b>>i)&1]
    gaps=[(a,c) for a,c in zip(sums,sums[1:]) if c-a>=4 and a<S/3]
    cand=[]
    for a,c in gaps:
        if (c-a)*(2*S-a)<=6*S: continue
        # q range: delta=6q-S>0, need (c-a)q>S and 6q<2S-a
        q=S//6
        while True:
            q=nextprime(q)
            if 6*q>=2*S-a: break
            if P%q==0 or (c-a)*q<=S: continue
            dl=6*q-S
            lo=max(q,(S*(q+1)-c*q)//dl,(S*(q+1))//(dl+1)); hi=-(-(q*(S-a))//dl)
            for r in range(lo+1,hi):
                if isprime(r) and P%r and r!=q:
                    E=S*(q+1)-dl*r
                    if S+a*q<E<c*q and E<r and E>0: cand.append((a,c,q,r,E))
    res.append(dict(P=P,factor=str(__import__('sympy').factorint(P)),n_divisors=len(ds),low_gaps_w4=gaps[:8],weird_candidates=cand[:5]))
    print(res[-1],flush=True)
json.dump(res,open('smallP.json','w'),indent=1)
