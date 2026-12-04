"""Two-neighbor direct candidate reconstruction at prescribed absolute excess."""
from collections import Counter
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
import json,sys
import sympy as sp
from shifted_neighbor_pair import divisors
from fermat_prime_certs import certify,verify
root=Path(__file__).resolve().parent

def prime_proof(n,large):
    if n<2**64:return bool(sp.isprime(n))
    if n not in large:
        assert sp.isprime(n)
        parts=[];F=1
        for q,k in sorted(sp.factorint(n-1).items(),reverse=True):
            q=int(q);k=int(k);assert prime_proof(q,large)
            sub=large[q] if q>=2**64 else dict(n=q,method='deterministic64')
            witness=next(a for a in range(2,n) if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1)
            parts.append(dict(prime=q,multiplicity=k,witness=witness,proof=sub));F*=q**k
            if F*F>n:break
        v=dict(n=n,method='Pocklington',parts=parts);assert verify(v);large[n]=v
    return True

def sum_gap(N,E):
    # Any summand is at most E. N is odd and N>E wherever called.
    assert N>E
    bits=1;coins=[]
    for d in range(1,E+1,2):
        if N%d:continue
        bits|=bits<<d;coins.append(d)
    return not (bits>>E)&1,coins

def run(limit,a,Emax):
    rows=[];large={};solutions=[];gap_controls=[];elig=sha256();gap_stream=sha256()
    for E in range(6,Emax+1,4):
        for side in (-1,1):
            st=Counter()
            for p in sp.primerange(3,limit+1):
                p=int(p);v=p**a;S=(p*v-1)//(p-1);F=2*(v+side)**2+E-2;f=sp.factorint(F)
                assert prod(int(t)**int(e) for t,e in f.items())==F and all(prime_proof(int(t),large) for t in f)
                st['first_prime_blocks']+=1
                for b in divisors({int(t):int(k) for t,k in f.items()}):
                    q=b-1
                    if q<=2 or q%2==0 or q==p or (2*(q-side*p)**2+(E-2)*p*p)%S:continue
                    if not sp.isprime(q):continue
                    x=v*q-side;N=x*x-1;M=x-side
                    tar,rem=divmod(2*x*x+E-2,S*b)
                    if rem:continue
                    st['two_block_divisibility']+=1
                    elig.update(f'{p} {a} {q} {side} {E} {x} {tar}\n'.encode())
                    gap,ds=sum_gap(N,E)
                    if gap:
                        st['actual_subset_gaps']+=1
                        gap_stream.update(f'{N} {E}\n'.encode())
                        if len(gap_controls)<80:gap_controls.append(dict(N=N,E=E,x=x,p=p,q=q,side=side,required_sigma_other=tar,divisors_at_most_E=ds))
                    if tar<=M or (tar%2==1)!=(isqrt(M)**2==M):continue
                    st['opposite_neighbor_factorizations']+=1;fm=sp.factorint(M)
                    assert prod(int(t)**int(k) for t,k in fm.items())==M and all(prime_proof(int(t),large) for t in fm)
                    value=prod((int(t)**(int(k)+1)-1)//(int(t)-1) for t,k in fm.items())
                    if value!=tar:continue
                    sig=value*S*b; assert sig==2*N+E
                    out=dict(N=N,sigma=sig,p=p,a=a,q=q,side=side,x=x,E=E,divisors_at_most_E=ds,subset_gap=gap,
                             opposite_prime_factors={str(t):int(k) for t,k in fm.items()})
                    solutions.append(out)
                    if gap:
                        assert prime_proof(q,large)
                        (root/'ALERT-SHIFTED-POWER-CANDIDATE.json').write_text(json.dumps(out));raise ArithmeticError(out)
            rows.append(dict(E=E,side=side,counts=st))
    data=dict(first_base_limit=limit,a=a,Emax=Emax,counts=rows,large_prime_certificates=large,actual=solutions,subset_gap_controls=gap_controls,local_sha256=elig.hexdigest(),actual_gaps_sha256=gap_stream.hexdigest())
    (root/f'shifted-power-excess-{limit}-{a}-{Emax}.json').write_text(json.dumps(data));print(len(solutions),[(r['E'],r['side'],r['counts'].get('actual_subset_gaps',0)) for r in rows],flush=True)
if __name__=='__main__':run(*map(int,sys.argv[1:]))
