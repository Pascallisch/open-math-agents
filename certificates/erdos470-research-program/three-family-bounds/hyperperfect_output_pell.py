"""Fix squarefree part u of sigma(x²) at a 3-free M*_2 square."""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
from sympy import factorint,primerange
from rational_outer_pair_finish import prime_certificate
import json,sys

def first_orbits(u):
    D=6*u;a0=isqrt(D);m=0;den=1;a=a0;period=[]
    while True:
        m=den*a-m;den=(D-m*m)//den;a=(a0+m)//den;period.append(a)
        if a==2*a0:break
    prev,P=0,1;last,Q=1,0;seeds=[];goal=(-2 if u==1 else 3)
    for i in range(2*len(period)):
        a=a0 if i==0 else period[(i-1)%len(period)]
        prev,P=P,a*P+prev;last,Q=Q,a*Q+last
        if P*P-D*Q*Q==goal:seeds.append((P,Q))
    assert P*P-D*Q*Q==1
    return D,P,Q,seeds

Psmall=tuple(map(int,primerange(2,30001)))
def sigma_status(x,S):
    rem=x;part=1
    if x==1:return S==1
    idx=0
    for H in (31,101,503,2003,10007,30000):
        while idx<len(Psmall) and Psmall[idx]<=H:
            p=Psmall[idx];idx+=1
            if rem%p:continue
            v=0
            while rem%p==0:rem//=p;v+=1
            part*=(p**(2*v+1)-1)//(p-1)
            if S%part:return False
        if rem==1:return part==S
        if S<=part*rem**2:return False
        m=(rem.bit_length()-1)//((H+1).bit_length()-1)
        if S*H**m>part*rem**2*(H+1)**m:return False
    if rem.bit_length()<=70:
        fs=factorint(rem)
        assert all(prime_certificate(int(p)) for p in fs)
        return S==part*prod((int(p)**(2*int(e)+1)-1)//(int(p)-1) for p,e in fs.items())
    return None

def run(U,digits):
    xmax=10**digits;stats=Counter();rows=[];unclear=[];controls=[];roots=[]
    for u in range(1,U+1,12):
        fac=factorint(u)
        if any(e!=1 or p%12 not in (1,11) for p,e in fac.items()):continue
        D,A,C,seeds=first_orbits(u)
        st=Counter(orbits=len(seeds));sha=sha256()
        for P,Q in seeds:
            while True:
                x,v=(Q,P//2) if u==1 else (P//3,Q)
                assert (P%2==0 if u==1 else P%3==0)
                if x>xmax:break
                assert x>0 and v>0 and 3*x*x-2*u*v*v==1
                st['points']+=1
                if x%2 and x%3 and x>1:
                    st['eligible']+=1;sha.update(f'{x} {v}\n'.encode())
                    matched=sigma_status(x,u*v*v)
                    if matched is None:unclear.append((u,str(x),str(v)))
                    elif matched:
                        z=x*x;nf=factorint(x)
                        assert all(prime_certificate(int(p)) for p in nf)
                        assert u*v*v==prod((int(p)**(2*int(e)+1)-1)//(int(p)-1) for p,e in nf.items())
                        record=dict(u=u,x=str(x),v=str(v),z=str(z),root_factors={str(p):int(e) for p,e in nf.items()},root_certificates={str(p):prime_certificate(int(p)) for p in nf})
                        roots.append(record);Path('ALERT-output-Pell-Mstar.json').write_text(json.dumps(record)+'\n')
                        q=3*z-2
                        if prime_certificate(q):
                            N=3*z*q;sn=4*u*v*v*(q+1);assert sn==2*N+2
                            record.update(N=str(N),sigma=str(sn),extra_prime=str(q),q_certificate=prime_certificate(q),omission='only 1 among divisors at most 2')
                            Path('ALERT-output-Pell-witness.json').write_text(json.dumps(record)+'\n');raise RuntimeError(record)
                elif x<=10000000 and sigma_status(x,u*v*v):controls.append((u,x,v))
                P,Q=A*P+D*C*Q,C*P+A*Q
        stats.update(st);rows.append((u,st,sha.hexdigest()))
    assert (1,1,1) in controls and (1,9,11) in controls and (13,3,1) in controls
    return dict(U=U,root_digits=digits,stats=stats,curves=len(rows),no_orbit=sum(r[1]['orbits']==0 for r in rows),rows=rows,unresolved=unclear,controls=controls,matched=roots)

if __name__=='__main__':print(json.dumps(run(*map(int,sys.argv[1:])),separators=(',',':')))
