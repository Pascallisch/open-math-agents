"""Independent short-interval solution for two fresh primes with arbitrary exponents."""
from collections import Counter
from hashlib import sha256
import json
from math import gcd,prod
from pathlib import Path
import sympy as sp
from shifted_power_excess import sum_gap,prime_proof
root=Path(__file__).resolve().parent

def run(A,B,K,h,s,lo,hi,callback,extra_mask=1):
    C=B*s;D=A*h-C;assert D>0 and lo>K
    counts=Counter();todo=[];ch=sha256()
    def terminal(H,S,base,low):
        C1=B*S;D1=A*H-C1
        if D1<=0:return
        leading=D1*(base-1)-C1
        assert leading!=0
        T,rem=divmod(K*(base-1)-C1,leading)
        if rem or T<base**low:return
        e=0
        while T%base==0:e+=1;T//=base
        if T==1:return e
    for p0 in sp.primerange(lo,hi+1):
        p=int(p0)
        if gcd(p,A*h*C*extra_mask)>1:continue
        counts['first_prime']+=1;ch.update(f'{p}\n'.encode())
        H=h*p;S=s*(p+1);C1=B*S;D1=A*H-C1
        if D1<=0:continue
        choices={C1//D1+1}
        r,rem=divmod(C1+K,D1)
        if rem==0:choices.add(r)
        for r in choices:
            if r<=p or gcd(r,A*H*C1*extra_mask)>1 or not sp.isprime(r):continue
            f=terminal(H,S,r,1)
            if f:callback(p,1,r,f)
        V=D*p-A*h
        lowden=V*(p+1)+D
        if lowden<=0:continue
        if V<=0:todo.append(p);continue
        lower=max(p+1,C*(p*p+p+1)//lowden+1)
        upper=A*h*(p-1)//V
        counts['second_integer_slots']+=max(0,upper-lower+1)
        for r in range(lower,upper+1):
            if not r%2 or gcd(r,A*h*C*extra_mask)>1 or not sp.isprime(r):continue
            counts['second_primes']+=1
            W=C*p*r-A*h*(p-1)*(r-1)
            assert W>0
            for b,other,minexp,othermin in [(p,r,2,1),(r,p,1,2)]:
                power=b**minexp;e=minexp
                while power*b*W<2*C*p*r:
                    S1=s*((power*b-1)//(b-1))
                    e1=terminal(h*power,S1,other,othermin)
                    if e1:
                        if b==p:callback(p,e,r,e1)
                        else:callback(p,e1,r,e)
                    power*=b;e+=1
    return dict(counts=counts,pending=todo,first_primes_sha256=ch.hexdigest())

def controls():
    for e,f in [(1,2),(4,2)]:
        p,r=7,17;t=p**e*r**f
        s=((p**(e+1)-1)//(p-1))*((r**(f+1)-1)//(r-1))
        A=pow(t,-1,s);B=(A*t-1)//s
        while gcd(A*B,t)>1:A+=s;B+=t
        actual=[]
        z=run(A,B,1,1,1,7,7,lambda *x:actual.append(x))
        assert not z['pending'] and (p,e,r,f) in actual
    return True

if __name__=='__main__':
    assert controls()
    fac={7:6,11:4,13:4,19:1,41:2}
    h=prod(p**e for p,e in fac.items());s=prod((p**(e+1)-1)//(p-1) for p,e in fac.items())
    hits=[]
    def check(p,e,r,f):
        t=h*p**e*r**f;s1=s*((p**(e+1)-1)//(p-1))*((r**(f+1)-1)//(r-1))
        assert 3*t-2*s1==9
        q,rem=divmod(t-4,3);row=dict(t=t,sigma_t=s1,factors={**fac,p:e,r:f},q=None if rem else q);hits.append(row)
        if rem or q<=6 or not sp.isprime(q) or gcd(3*q,t)!=1:return
        N=3*q*t;sig=4*(q+1)*s1;assert sig==2*N+6
        gap,ds=sum_gap(N,6);row.update(N=N,sigma=sig,small=ds)
        if gap:
            proofs={};assert all(prime_proof(p,proofs) for p in [3,q,*row['factors']])
            row['prime_certificates']=proofs;(root/'ALERT-TWO-TERMINAL-POWERS.json').write_text(json.dumps(row))
            raise ArithmeticError(row)
    z=run(3,2,9,h,s,3844831,7689661,check,extra_mask=10)
    z.update(factors=fac,h=h,s=s,range=[3844831,7689661],reduced_equations=hits,controls=True)
    (root/'audit-two-terminal-powers-v3-r7.json').write_text(json.dumps(z));print(z)
