"""Independent interval reconstruction for Posca 61e2e261; last q is a single quotient."""
from collections import Counter
from math import isqrt
from pathlib import Path
import json,sys
import sympy as sp
root=Path(__file__).resolve().parent

def limits(a,b,last,r):
    d=b-a
    if d<=0:return 1,0
    # The new coefficient must stay below b*p²+1. Search the first integer reaching the crossing.
    p=(a+isqrt(a*a+4*a*d))//(2*d)
    while d*p*p<a*(p+1):p+=1
    p=max(last+1,p)
    # Bernoulli: admissible x is strictly below r*b/d.
    hi=(r*b-1)//d
    left,right=p-1,hi+1
    while left+1<right:
        x=(left+right)//2
        if a*(x*x+x+1)**r>b*x**(2*r):left=x
        else:right=x
    return p,left

def jobs(c,k,K=None,L=None):
    a=142*((11**(c+1)-1)//10) if K is None else K
    b=1875*11**(c-1) if L is None else L
    out=[]
    def rec(a,b,prefix,r):
        lo,hi=limits(a,b,prefix[-1] if prefix else 22,r)
        if hi<lo:return
        if r==2:
            out.append([a,b,lo,hi,prefix]);return
        for p in sp.primerange(lo,hi+1):
            rec(a*(p*p+p+1),b*p*p,prefix+[int(p)],r-1)
    rec(a,b,[],k)
    return out

def main():
    cases=[(c,k) for c in (2,6) for k in range(3,7) if (c,k)!=(6,6)]
    total=[]
    for c,k in cases:
        for a,b,lo,hi,prefix in jobs(c,k):
            total.append((c,k,a,b,lo,hi,prefix))
    for i,qs in enumerate(((23,29,31),(23,29,31,37),(29,41,43,59,61))):
        X=Y=1
        for q in qs:X*=q*q+q+1;Y*=q*q
        K=pow(X,-1,Y);L=(K*X-1)//Y
        for a,b,lo,hi,prefix in jobs(1,len(qs),K,L):total.append((0,i,a,b,lo,hi,prefix))
    (root/'audit-posca-22-jobs.tsv').write_text(''.join(f'{c} {k} {a} {b} {lo} {hi} '+','.join(map(str,pre))+'\n' for c,k,a,b,lo,hi,pre in total))
    largest=max(total,key=lambda z:z[5]);print('regions',len(total),'largest',largest,flush=True)
if __name__=='__main__':main()
