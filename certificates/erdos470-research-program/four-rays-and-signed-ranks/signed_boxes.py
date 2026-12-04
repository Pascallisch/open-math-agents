"""Solve 2 sigma(h)=3h+s, s=+1 or -1, for odd h coprime to 3 by disjoint exponent intervals."""
import argparse
from collections import Counter
from functools import lru_cache
from math import gcd,prod
from pathlib import Path
import json
from sympy import primerange,isprime

@lru_cache(maxsize=100000)
def block(p,a):
    v=p**a
    return v,(v*p-1)//(p-1)

def run(rank,cap,sign=1):
    assert sign in (-1,1)
    counts=Counter()
    pending=[]
    maxima=Counter()
    def visit(fixed,opened,left,last):
        counts['nodes']+=1
        bases=[p for p,e in (*fixed,*opened)]
        radical=prod(bases)
        n=S=1
        for p,e in fixed:
            v,s=block(p,e)
            n*=v;S*=s
        if gcd(S,3*radical)!=1:
            counts['closed sigma conflict']+=1;return
        opens=[]
        for p,a in opened:
            while gcd(block(p,a)[1],3*radical)!=1:
                a+=1
            opens.append((p,a))
        opened=tuple(opens)
        N=n*prod(block(p,e)[0] for p,e in opened)
        sig=S*prod(block(p,e)[1] for p,e in opened)
        delta=3*N-2*sig
        if delta==-sign and not left:
            assert all(isprime(p) for p in bases)
            assert 2*sig==3*N+sign
            alert={'h':N,'sigma_h':sig,'factors':[*fixed,*opened],'rank':rank,'sign':sign}
            kind='ordinary' if sign==1 else 'auxiliary'
            Path(__file__).with_name('ALERT-'+kind+'.json').write_text(json.dumps(alert)+'\n')
            raise RuntimeError('Exact equation satisfied; inspect the candidate')
        if delta<0:
            counts['abundant minimum']+=1
            return
        assert delta>0
        A=S*prod(p for p,e in opened)
        B=n*prod(p-1 for p,e in opened)
        gap=3*B-2*A
        assert gap!=0
        def split():
            i=min(range(len(opened)),key=lambda j:opened[j][0]**(opened[j][1]+1))
            p,a=opened[i]
            rest=opened[:i]+opened[i+1:]
            visit(fixed+((p,a),),rest,left,last)
            visit(fixed,rest+((p,a+1),),left,last)
        if not left and len(opened)==1:
            p,minimum=opened[0]
            den=2*p*S-3*(p-1)*n
            if den>0:
                value,remainder=divmod(2*S+sign*(p-1),den)
                if not remainder:
                    e=0
                    while value>1 and value%p==0:
                        e+=1;value//=p
                    if value==1 and e>=minimum:
                        visit(fixed+((p,e),),(),0,last)
            counts['exact final exponent']+=1
            return
        if gap<0:
            assert opened
            split()
            return
        if not left:return
        if not opened and left==1:
            d=3*n-2*S
            q,rem=divmod(2*S-sign,d)
            options=[]
            if rem==0:options.append((q,1))
            q,rem=divmod(3*n,d)
            if rem and q>1:
                v,r=divmod(2*S+sign*(q-1),rem)
                if not r:
                    e=0
                    while v>1 and v%q==0:v//=q;e+=1
                    if v==1 and e>=2:options.append((q,e))
            for q,e in options:
                if q>last and isprime(q):visit(fixed+((q,e),),(),0,q)
            counts['exact final']+=1
            return
        lo=last+1;hi=(3*B*left-1)//gap
        if left==1:
            lo=max(lo,(3*N+delta-1)//delta-2)
        if hi<lo:return
        if hi-lo>cap:
            if opened and left==1:
                split();return
            pending.append([fixed,opened,left,last,lo,hi]);return
        maxima[left]=max(maxima[left],hi)
        for p in primerange(lo,hi+1):
            p=int(p)
            if S%p:
                visit(fixed,opened+((p,1),),left-1,p)
    visit((),(),rank,3)
    return dict(rank=rank,sign=sign,cap=cap,counts=counts,maxima=maxima,pending=pending)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('rank',type=int);parser.add_argument('cap',type=int);parser.add_argument('--sign',type=int,choices=(-1,1),default=1)
    a=parser.parse_args()
    data=run(a.rank,a.cap,a.sign)
    print(json.dumps(data,separators=(',',':')))
