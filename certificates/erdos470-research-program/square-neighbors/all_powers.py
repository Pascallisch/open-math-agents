"""Finite search in x +/- 1 = A*q^e at prescribed positive excess."""
from collections import Counter
from math import isqrt, prod
import argparse, json
from pathlib import Path
from sympy import divisors, factorint, isprime, primerange


def sig(n):
    return prod((p**(e+1)-1)//(p-1) for p,e in factorint(n).items())


def possible(a,eps,excess):
    linear=2*(a+eps)**2+excess-2
    if linear:  # The omitted infinite case is reported explicitly in the receipt.
        for d in divisors(linear):
            q=int(d)-1
            if q>=3 and isprime(q) and a%q:yield q,1
    u,v=excess+4*eps*a,2*a*a-excess
    resultant=u*u+u*v+v*v
    assert resultant>0
    for d in divisors(resultant):
        root=isqrt(4*d-3)
        if root*root!=4*d-3 or root%2==0:continue
        q=(root-1)//2
        if q>=3 and isprime(q) and a%q:yield q,2
    cap=excess+(12*a+2*a*a)//9+1
    for q in primerange(3,cap+1):
        fourth=excess*q*q+4*a*q+2*a*a
        if q**3>=fourth:break
        if a%q==0:continue
        exact=excess*q*q-4*eps*a*q+2*a*a
        assert exact>0
        e,power=3,q**3
        while power<exact:
            if exact%((power*q-1)//(q-1))==0:yield q,e
            e+=1;power*=q


def omitted_divisors(n,excess):
    available={0:()}
    for d in range(1,min(n-1,excess)+1):
        if n%d:continue
        for old,subset in list(available.items()):
            if old+d<=excess and old+d not in available:available[old+d]=subset+(d,)
        if excess in available:return list(available[excess])
    return None


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    values=[*range(2,129,2),354,546,1386]
    stats=Counter();found=[]
    for a in range(1,100,2):
        for eps in (-1,1):
            for E in values:
                for q,e in possible(a,eps,E):
                    x=a*q**e-eps
                    n=x*x-1
                    stats[str(e)]+=1
                    sigma1=sig(a)*(q**(e+1)-1)//(q-1)
                    need=2*n+E
                    if need%sigma1:continue
                    if sig(x-eps)*sigma1!=need:continue
                    subset=omitted_divisors(n,E)
                    row=dict(a=a,eps=eps,E=E,q=q,e=e,x=x,N=n,subset=subset)
                    found.append(row)
                    if subset is None:print('CANDIDATE',row,flush=True)
    found.sort(key=lambda r:(r['a'],r['eps'],r['q'],r['e']))
    out=dict(bound_a=99,excesses=values,exception={'a':1,'eps':-1,'E':2,'e':1},
             filtered_by_exponent=dict(stats),solutions=found)
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print('decompositions',len(found),'distinct N',sorted({r['N'] for r in found}),'weird',[r['N'] for r in found if r['subset'] is None])


if __name__=='__main__':main()
