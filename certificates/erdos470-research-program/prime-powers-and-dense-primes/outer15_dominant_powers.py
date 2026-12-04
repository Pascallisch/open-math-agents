"""Independent divisor-sum audit for dominant nonlinear blocks in both signed 5/4 equations."""
from collections import Counter
from pathlib import Path
from math import gcd,prod
from sympy import primerange,factorint,isprime
import json,hashlib
R=Path(__file__).resolve().parent
small=tuple(int(r) for r in primerange(3,250))

def compatible(n,p):return n%2==1 and not any(n%q==0 for q in (3,5,7,11,29)) and n%(13*17)!=0 and not(n%13==0 and p==17 or n%17==0 and p==13) and n%p!=0

def sigma_check(n,want,ct):
    remain=n;v=want
    for r in small:
        if remain%r:continue
        f=1
        while remain%r==0:remain//=r;f=f*r+1
        if v%f:ct['proper_block_obstruction']+=1;return False
        v//=f
    F=factorint(remain);assert prod(int(q)**int(a) for q,a in F.items())==remain and all(isprime(q) for q in F)
    ct['factored_cofactor']+=1
    return v==prod((int(q)**(int(a)+1)-1)//(int(q)-1) for q,a in F.items())

def main():
    counts={t:Counter() for t in (1,-5)};record=[];hashes={t:hashlib.sha256() for t in counts};out=[]
    for q in primerange(13,1000001):
        p=int(q)
        if p==29:continue
        k=4 if p%4==1 else 2;w=p*p;a=2
        while w<=10**18:
            P=(p*w-1)//(p-1)
            for t,ct in counts.items():
                ct['prime_powers']+=1;u0=k*P+t*p;sg0=k*w+t*(p-1)
                if u0%5 or sg0%4:continue
                u=u0//5;s=sg0//4;ct['integral']+=1
                if u<1 or u>w or not compatible(u,p):continue
                ct['locally_admissible']+=1; hashes[t].update(f'{p},{a},{u},{s}\n'.encode())
                if gcd(u*p,s*P)!=1:ct['gcd_obstruction']+=1;continue
                if sigma_check(u,s,ct):
                    n=u*w;g=s*P;assert 5*n-4*g==t
                    row=dict(t=t,X=str(n),sigmaX=str(g),p=p,a=a,h=u,F=dict(factorint(u)))
                    if t==-5 or t==1 and isprime(5*n-6):
                        N=15*n if t==-5 else 15*n*(5*n-6);sg=24*g if t==-5 else 24*g*(5*n-5)
                        row.update(N=str(N),sigmaN=str(sg),small=[j for j in range(1,31) if N%j==0]);(R/'ALERT-outer15-dominant.json').write_text(json.dumps(row)+'\n');raise RuntimeError(row)
                    out.append(row)
            a+=1;w*=p
    # Both values of the integral parameter occur with genuine sigma at a dominant cube on an alternate displacement.
    for h,p,t,k in [(5,23,-1105,2),(625,3121,-38975051,4),(7,11,-263,2)]:
        a=3;w=p**a;f=(w*p-1)//(p-1);u,v=k*f+t*p,k*w+t*(p-1)
        assert u==5*h and v%4==0 and sigma_check(h,v//4,Counter()) and 5*h*w-v*f==t
        record.append([h,p,a,t,k,v//4])
    data=dict(counts=counts,local_hash={t:v.hexdigest() for t,v in hashes.items()},controls=record,exact=out)
    (R/'outer15-dominant-powers.json').write_text(json.dumps(data,indent=2)+'\n');print(data)
if __name__=='__main__':main()
