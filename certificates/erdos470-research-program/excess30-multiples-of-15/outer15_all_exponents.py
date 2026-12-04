"""Entire 15Q, E=30 route with at most two primes beyond 30, every exponent free."""
from fractions import Fraction
from functools import lru_cache
from itertools import combinations,product
from math import prod
from bisect import bisect_left
from pathlib import Path
from sympy import primerange,nextprime
import json,hashlib
R=Path(__file__).resolve().parent
@lru_cache(None)
def f(p,e):
    w=p**e;return w,(w*p-1)//(p-1)
def family(H,S,E,qs,lower=None):
    found=[];stats=[0,0,0,0];trace=hashlib.sha256()
    def visit(U,axis):
        stats[0]+=1;n=H;sg=S
        for q,e in zip(qs,U):
            w,t=f(q,e);n*=w;sg*=t
        if sg>=2*n+E:
            if sg==2*n+E:found.append((U,str(n),str(sg)))
            stats[1]+=1;return
        if not axis:stats[2]+=1;return
        a=sg;b=n
        for i in axis:
            q=qs[i];w,t=f(q,U[i]);a=a//t*q*w;b=b*(q-1)
        # Replaced the index by its saturated limit on free coordinates.
        if a<=2*b:stats[2]+=1;return
        # With all remaining exponents increased together the increasing (sigma-E)/N reaches 2.
        stats[3]+=1;step=1;L=list(U);B=list(U)
        while True:
            for i in axis:B[i]=U[i]+step
            N=H*prod(f(q,e)[0] for q,e in zip(qs,B))
            sig=S*prod(f(q,e)[1] for q,e in zip(qs,B))
            if sig>=2*N+E:break
            step*=2
        if sig==2*N+E:found.append((tuple(B),str(N),str(sig)))
        trace.update(f'{U} {axis} {step}\n'.encode())
        for i in axis:
            nxt=tuple(j for j in axis if j!=i)
            for v in range(U[i],B[i]):
                L[i]=v;visit(tuple(L),nxt)
            L[i]=B[i]
    visit(tuple(lower) if lower is not None else (1,)*len(qs),tuple(range(len(qs))))
    return found,stats,trace.hexdigest()
def leastmax(P):
    I=Fraction(8,5)*prod(Fraction(q,q-1) for q in P)
    return I
def main():
    controls=[]
    for H,S,E,qs,want in [(15,24,30,(3,),None),(9,13,921,(5,7),((2,2),'11025','22971')),(1,1,4,(2,5,7),((1,1,1),'70','144'))]:
        if want is None:continue
        ans,st,_=family(H,S,E,qs);assert want in ans
        controls.append([H,S,E,qs,ans,st])
    # Every missing-target subset at exact copies of 3,5. Extra primes <=30 have singleton effect when allowed.
    permitted=[];allsmall=(7,11,13,17,19,23,29)
    for mask in range(1<<len(allsmall)):
        T=tuple(p for j,p in enumerate(allsmall) if mask>>j&1)
        n=15*prod(T);D=[d for d in range(1,31) if n%d==0];bits=1
        for d in D:bits|=bits<<d
        allowed=not(bits>>30)&1
        assert allowed==(set(T)<=set([13,17,19,23]) and not ({13,17}<=set(T)))
        if allowed:permitted.append(T)
    rows=[];st=[0]*4;Pstar=(13,19,23);I=leastmax(Pstar)
    assert I*Fraction(31,30)<2
    maxq=0;hits=[]
    for T in permitted:
        I=leastmax(T)
        for k in range(3):
            C=[()]
            if k:
                C=[]
                for p0 in primerange(31,30000):
                    p=int(p0)
                    if I*(Fraction(p,p-1)**k)<=2:break
                    if k==1:C.append((p,));continue
                    z=I*Fraction(p,p-1)
                    assert z<2
                    bound=(2*z.denominator-1)//(2*z.denominator-z.numerator)
                    maxq=max(maxq,bound)
                    for q in primerange(p+1,bound+1):C.append((p,int(q)))
                else:raise RuntimeError('prime-cap reached')
            for ex in C:
                qs=tuple(sorted(T+ex));sol,ct,digest=family(15,24,30,qs)
                rows.append([T,ex,ct,digest]);st=[a+b for a,b in zip(st,ct)]
                if sol:
                    for U,n,s in sol:
                        out=dict(N=n,sigma=s,E=30,F=((3,1),(5,1))+tuple(zip(qs,U)),small_D=[d for d in range(1,31) if int(n)%d==0])
                        (R/'ALERT-outer15-fixed-rank.json').write_text(json.dumps(out)+'\n');raise RuntimeError(str(out))
    out=dict(E=30,local_choices=permitted,controls=controls,rows=rows,stats=st,largest_second_possible=maxq,hits=hits)
    (R/'outer15-two-rough-all-exponents.json').write_text(json.dumps(out,separators=(',',':'))+'\n')
    print(len(permitted),len(rows),st,maxq,len(hits))
if __name__=='__main__':main()
