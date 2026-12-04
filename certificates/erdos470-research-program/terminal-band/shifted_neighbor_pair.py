"""An odd repeated base and one unrestricted singleton in a neighbor of a square shift."""
from collections import Counter
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
import json,sys
import sympy as sp
root=Path(__file__).resolve().parent

def divisors(fac):
    vals=[1]
    for p,e in fac.items():
        old=vals.copy();power=1
        for _ in range(e):
            power*=p;vals.extend(k*power for k in old)
    return vals

def run(cut,a,side):
    assert side in (1,-1)
    counts=Counter();survivors=[];samples=[];stream=sha256()
    for p in sp.primerange(3,cut+1):
        p=int(p);v=p**a
        # u=x+side=p^a q.  Modulo q+1, x is -(p^a+side).
        denominator=abs(v+side)
        fac=sp.factorint(denominator)
        assert prod(int(t)**int(e) for t,e in fac.items())==denominator
        assert all(t<2**64 and sp.isprime(t) for t in fac)
        df={int(t):2*int(e) for t,e in fac.items()};df[2]=df.get(2,0)+1
        counts['bases']+=1
        S=(v*p-1)//(p-1)
        reduced=S//gcd(S,2)
        for d in divisors(df):
            q=d-1
            if q<3 or q%2==0 or p==q or (q-side*p)**2%reduced:continue
            if not sp.isprime(q):continue
            x=v*q-side;M=v*q-2*side;B=S*d
            target,rem=divmod(2*x*x,B)
            if rem:continue
            counts['block_divisibility']+=1
            stream.update(f'{p} {a} {q} {x} {target}\n'.encode())
            if len(samples)<6:samples.append(dict(p=p,q=q,x=x,target=target))
            if target<=M or (target%2==1)!=(isqrt(M)**2==M):continue
            # Every prime of the opposite neighbor is coprime to the target sigma.
            if gcd(M,target)!=1:continue
            counts['opposite_neighbor_factorizations']+=1
            fm=sp.factorint(M)
            assert prod(int(t)**int(e) for t,e in fm.items())==M
            if any(t>=2**64 for t in fm):
                survivors.append(dict(p=p,a=a,q=q,x=x,reason='large prime factor needs certificate',factors={str(t):int(e) for t,e in fm.items()}));continue
            assert all(sp.isprime(t) for t in fm)
            sigma=prod((int(t)**(int(e)+1)-1)//(int(t)-1) for t,e in fm.items())
            if sigma==target:
                N=x*x-1;assert sigma*B==2*N+2
                rec=dict(N=N,sigma=2*N+2,x=x,p=p,a=a,q=q,other_factors={str(t):int(e) for t,e in fm.items()},side=side)
                (root/'ALERT-SHIFTED-NEIGHBOR.json').write_text(json.dumps(rec));raise ArithmeticError(rec)
    rec=dict(limit=cut,exponent=a,side=side,counts=counts,divisibility_samples=samples,pending=survivors,block_divisibility_sha256=stream.hexdigest())
    (root/f'shifted-neighbor-{side}-{a}-{cut}.json').write_text(json.dumps(rec));print(counts,len(survivors),flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
