"""Complete modular exponent periods for unbounded dominating exponents at fixed q."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
import json,sys
import sympy as sp
root=Path(__file__).resolve().parent

@lru_cache(25000)
def allowed(t,a,period,E):
    base=1;bits=0
    for i in range(period):
        v=(base-E*a)%t
        if t==16:
            ok=v==2
        else:
            ok=not v or pow(2*v%t,(t-1)//2,t)==1
        if ok:bits|=1<<i
        base=(base*a+1)%t
    assert base==1%t
    return bits

def norm_mask(q,M,E,primes):
    mask=2*((1<<M)-1)//3
    used=[]
    for t in primes:
        a=q%t
        if t==16:period=16
        elif a==0:period=1
        elif a==1:period=t
        else:period=t-1
        if M%period:continue
        m=allowed(t,a,period,E);mask&=m*((1<<M)-1)//((1<<period)-1)
        used.append(t)
        if not mask:return 0,used
    return mask,used

def run(cap,M):
    assert M%16==0
    primes=[16]+[d+1 for d in sp.divisors(M) if d>1 and sp.isprime(d+1)]
    primes=sorted(map(int,primes));st=Counter();closed=[];openr=[];signed=sha256();removed=sha256()
    assert norm_mask(7,M,2794,primes)[0]>>5&1
    for q in sp.primerange(3,cap+1):
        q=int(q);st['prime_bases']+=1
        if q%8 not in (1,7):st['chi2']+=1;continue
        if isqrt(2*(q-1))**2==2*(q-1):st['square_coefficient']+=1;continue
        w,u=norm_mask(q,M,2,primes)
        if not w:
            st['complete_local_obstruction']+=1;removed.update(f'{q} {u[-1]}\n'.encode())
            if cap<100000000:closed.append([q,u[-1]])
            continue
        st['survivors']+=1;openr.append([q,w.bit_count(),(w&-w).bit_length()-1])
        signed.update(f'{q} {w:x}\n'.encode())
    z=dict(q_max=cap,exponent_period=M,moduli=primes,counts=st,completed=closed,completed_sha256=removed.hexdigest(),survivors=openr,surviving_masks_sha256=signed.hexdigest())
    (root/f'dominant-whole-exponents-{cap}-{M}.json').write_text(json.dumps(z));print(st,'moduli',primes,'residual',openr[:8],flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
