#!/usr/bin/env python3
"""Conservative prime grids and exact interval refinement, no upper bound on u."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache
from math import gcd
from pathlib import Path
import runpy,sys
BASE=B=10**8
Q=27*2**61-1
T=F(2*Q,Q+1)
step=int(sys.argv[1]) if len(sys.argv)>1 else 62
C=2**step
PRE=runpy.run_path(str(Path(__file__).with_name("base-v3-boxes.py")))
val=PRE['val']
next_e=PRE['next_e']

def not_rejected(p):
    if p<3 or p%2==0:return p==2
    for a in (3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97):
        if p%a==0:return p==a
    d=p-1;s=0
    while d%2==0:d//=2;s+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37,41):
        if a>=p:continue
        if gcd(a,p)>1:return False
        x=pow(a,d,p)
        if x==1 or x==p-1:continue
        for _ in range(s-1):
            x=x*x%p
            if x==p-1:break
        else:return False
    return True

def grid(B,C):
    few=[]
    S=F(0)
    for c in range(4):
        x=2*3**c
        while x<=C:
            if x>B and not_rejected(x-1):
                few.append(x-1)
            x*=2
        S+=F(2,x-2)
    return sorted(few),S

def cutoff_step(l,h,ps,bads,ee,fixed,k,tail,S,stats,retained):
    stats['height']+=1
    if l>=2:
        stats['high']+=1;return
    if h*tail<=T:
        stats['low']+=1;return
    if len(fixed)==len(ps) or k>=200:
        retained.append((l,h,ps,bads,ee,fixed))
        return
    disp={p:val(p)-val(p,ee[p]) for p in ps if p not in fixed}
    p=max(disp,key=lambda z:(disp[z],-z))
    if disp[p]<=S/64:
        retained.append((l,h,ps,bads,ee,fixed))
        return
    e=ee[p];a=next_e(e+2,bads[p]);old=val(p,e)
    cutoff_step(l,h*old/val(p),ps,bads,ee,fixed|{p},k+1,tail,S,stats,retained)
    cutoff_step(l*val(p,a)/old,h,ps,bads,ee|{p:a},fixed,k+1,tail,S,stats,retained)

def main():
    menu,S=PRE['make_unrestricted_menu']()
    boxes=[]
    PRE['solve'](menu,T,S,boxes=boxes)
    M,R=grid(B,C);tail=1/(1-R)
    print('base',len(boxes),'new slots',len(M),M,'tail bound',float(R),flush=True)
    suffix=[F(1)]*(len(M)+1)
    for j in range(len(M)-1,-1,-1):
        suffix[j]=suffix[j+1]*val(M[j])
    stats=Counter();retained=[]
    def supports(i,l,h,ps,bads,ee,fixed):
        stats['support']+=1
        if l>=2 or h*suffix[i]*tail<=T:
            return
        if i==len(M):
            cutoff_step(l,h,ps,bads,ee,fixed,0,tail,R,stats,retained)
            return
        p=M[i]
        supports(i+1,l,h,ps,bads,ee,fixed)
        supports(i+1,l*val(p,2),h*val(p),ps|{p},bads|{p:frozenset()},ee|{p:2},fixed)
    for v in boxes:
        supports(0,*v)
    print('stats',dict(stats),'retained',len(retained),flush=True)
    from functools import reduce
    if retained:
        print('range of ranks',min(len(v[2]) for v in retained),max(len(v[2]) for v in retained),flush=True)
        print('forced',sorted(reduce(set.intersection,(set(v[2]) for v in retained))),flush=True)
        print('up to 3 samples',[(sorted(v[2]),dict(sorted((p,v[4][p]) for p in v[5]))) for v in retained[:3]],flush=True)
    return retained

if __name__=="__main__":
    main()
