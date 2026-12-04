"""Certify all odd abundant integers over an initial finite prime alphabet."""
from bisect import bisect_right
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import isqrt, prod
import sys

def solve(n,fs,goal,ps):
    if not goal:return []
    A=B=[1]
    blocks=[]
    for q,P in zip(ps,fs):
        if P==1:continue
        pw=[1]
        while pw[-1]!=P:pw.append(pw[-1]*q)
        blocks.append(pw)
    for pw in sorted(blocks,key=len,reverse=True):
        if len(A)>len(B):
            A,B=B,A
        A=[a*b for a in A for b in pw]
    if len(A)>len(B):A,B=B,A
    B.sort();A.sort()
    lo_cap=25000
    ds=sorted(a*b for a in A for b in B[:bisect_right(B,lo_cap//a)] if a*b<n)
    for keep in (1000,5000,15000):
        remaining=goal
        limit=n-1
        used=[]
        while remaining>lo_cap:
            hi=min(limit,remaining-keep)
            best=0
            for a in A:
                if a>hi:break
                i=bisect_right(B,hi//a)-1
                if i>=0:best=max(best,a*B[i])
            if best==0:break
            used.append(best)
            remaining-=best
            limit=best-1
        if remaining>lo_cap:continue
        stages=[1];dss=[];mask=(1<<(remaining+1))-1
        for d in ds:
            if d>min(limit,remaining):break
            dss.append(d)
            stages.append((stages[-1]|(stages[-1]<<d))&mask)
            if stages[-1]>>remaining:
                for i in range(len(stages)-1,0,-1):
                    if not ((stages[i-1]>>remaining)&1):
                        remaining-=dss[i-1];used.append(dss[i-1])
                assert remaining==0 and sum(used)==goal and len(set(used))==len(used) and all(0<d<n and n%d==0 for d in used)
                return used
    return None

def run(bound, output=None, solver=solve):
    ps=[p for p in range(3,bound+1,2) if all(p%d for d in range(2,isqrt(p)+1))]
    stats=Counter()
    digest=sha256()
    largest=0
    maxcoins=0
    uncovered=[]
    certificates={} if output else None
    def visit(n,low,high,axes,powers):
        nonlocal largest,maxcoins
        stats['nodes']+=1
        if high<=2:
            stats['nonabundant upper']+=1
            return
        if low>=2:
            S0=low*n
            assert S0.denominator==1
            w,S=n,S0.numerator
            factors=list(powers)
            while True:
                possible=[]
                for i,(p,P) in enumerate(zip(ps,factors)):
                    if P==1:
                        continue
                    sg=(p*P-1)//(p-1)
                    if S*(sg-1)>=2*w*sg:
                        possible.append((p,i,sg))
                if not possible:
                    break
                p,i,sg=max(possible)
                S=(S//sg)*((sg-1)//p)
                w//=p
                factors[i]//=p
            assert w==prod(factors) and S==prod((p*P-1)//(p-1) for p,P in zip(ps,factors))
            if S==2*w:
                stats['perfect ancestor']+=1
                return
            witness=solver(w,factors,S-2*w,ps)
            if witness is None:
                uncovered.append((w,factors))
                return
            assert all(0<d<w and w%d==0 for d in witness)
            assert len(witness)==len(set(witness)) and sum(witness)==S-2*w and n%w==0
            if certificates is not None:
                certificates[w]=witness
            stats['witnesses']+=1
            if w>10**21:
                stats['witnesses above 10^21']+=1
            largest=max(largest,w)
            maxcoins=max(maxcoins,len(witness))
            digest.update((str(w)+' '+','.join(map(str,witness))+'\n').encode())
            return
        assert axes
        pP,p,idx=min(axes)
        tail=[x for x in axes if x[2]!=idx]
        visit(n,low,high*Fraction(pP-1,pP),tail,powers)
        upper_power=p*pP
        lifted=list(powers)
        lifted[idx]*=p
        visit(n*p,low*Fraction(upper_power-1,(pP-1)*p),high,tail+[(upper_power,p,idx)],lifted)
    visit(1,Fraction(1),prod(Fraction(p,p-1) for p in ps),[(p,p,i) for i,p in enumerate(ps)],[1]*len(ps))
    print('largest permitted input prime',bound,'actual alphabet',ps)
    print('stats',dict(stats))
    print('largest represented ancestor',largest,'largest witness length',maxcoins)
    print('SHA256 of all represented ancestors and exact omission lists in tree order',digest.hexdigest())
    if certificates is not None:
        with open(output,'w') as stream:
            for w,ds in sorted(certificates.items()):
                print(w,*ds,file=stream)
        print('distinct minimal abundant divisors',len(certificates))
    print('uncovered',len(uncovered),uncovered[:5])
    assert not uncovered

if __name__=='__main__':
    run(int(sys.argv[1]),sys.argv[2] if len(sys.argv)>2 else None)
