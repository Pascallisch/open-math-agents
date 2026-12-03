"""Audit selected higher-rank prefixes using a deficiency diagonal and the exact divisor sum."""
from collections import Counter
from math import gcd,prod
from pathlib import Path
import json

directory=Path(__file__).resolve().parent
B0=(31,37,43,67,79,103,109)


def ordinary(limit):
    flags=bytearray([1])*(limit+1)
    for p in range(2,limit+1):
        if flags[p]:
            for j in range(p*p,limit+1,p):flags[j]=0
    return [p for p in range(110,limit+1) if flags[p] and p%3==1 and p%7!=6]


def candidates(t,h,s,E,b,cap_last):
    D=t*s-2*(t-1)*h
    assert D
    if D>0:
        maximum=(s-1)//D
    else:
        limit_q=(t*s-1)//(-D)
        if limit_q<=cap_last:return
        maximum=s*(limit_q+1)+E*(t-1)
    z,ratio=(9,3) if t==3 else (7**b,7**9)
    while z<=maximum:
        n=h*z
        sigma=s*((t*z-1)//(t-1))
        deficit=2*n-sigma
        assert deficit>0
        yield z,divmod(sigma-E,deficit)
        z*=ratio


def inspect(fs,M,S,k,ct):
    if 7*S<=8*M:return
    ct['prefixes']+=1
    b=2 if k%2 else 5
    j=2;X=9;Y=7**b
    while (3*X-1)*(7*Y-1)*S <24*X*Y*M:
        j+=1
        X*=3
        if j>b:Y*=7
    for base,lo,hi,step,t in ((3,2,j,1,7),(7,b,max(b,j),9,3)):
        for fixed in range(lo,hi,step):
            x=base**fixed
            h=x*M;s=S*((base*x-1)//(base-1))
            for z,(q,rem) in candidates(t,h,s,6,b,fs[-1]):
                if base==7 and z<3**j:continue
                ct['quotients']+=1
                if rem or q<=fs[-1]:continue
                ct['integral']+=1
                # Save any integral candidate before relying on its primality.
                X,Y=(x,z) if base==3 else (z,x)
                assert ((3*X-1)//2)*((7*Y-1)//6)*S*(q+1)==2*X*Y*M*q+6
                path=directory/'ALERT-independent.json'
                path.write_text(json.dumps(dict(X=str(X),Y=str(Y),small=fs,q=str(q)))+'\n')
                raise ArithmeticError('Inspect the integral terminal candidate.')


def main():
    assert not (directory/'ALERT-independent.json').exists()
    assert (49,(5,0)) in candidates(7,27,40,450,2,1)
    M0=prod(B0);S0=prod(p+1 for p in B0)
    choices=[p for p in ordinary(997) if gcd(p,S0)==1 and gcd(p+1,M0)==1]
    assert len(choices)==47
    ct={k:Counter() for k in (11,12,13)}
    def visit(fs,M,S,options):
        k=len(fs)+1
        if k in ct:inspect(fs,M,S,k,ct[k])
        if k==13:return
        for pos,q in enumerate(options):
            later=[p for p in options[pos+1:] if (p+1)%q]
            visit(fs+(q,),M*q,S*(q+1),later)
    visit(B0,M0,S0,choices)
    for k,d in ct.items():
        print('rank',k,'positive prefixes',d['prefixes'],'exact quotients',d['quotients'],'integral terminals',d['integral'])
    print('total positive prefixes',sum(d['prefixes'] for d in ct.values()),'total quotients',sum(d['quotients'] for d in ct.values()),
          'integral terminals',sum(d['integral'] for d in ct.values()))


if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required.')
    main()
