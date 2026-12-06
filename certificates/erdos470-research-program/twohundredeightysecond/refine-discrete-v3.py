#!/usr/bin/env python3
"""Exact refinement of v3=3 interval boxes by discrete supplier windows."""
from collections import Counter
from fractions import Fraction as F
from functools import lru_cache,reduce
from math import prod,gcd
from pathlib import Path
import runpy,sys
root=Path(__file__).resolve().parent
argv=sys.argv.copy()
sys.argv=[str(root/"refine-infinite-v3.py")]
base=runpy.run_path(sys.argv[0])
sys.argv=argv
val=base['val']
grid=base['grid']
not_rejected=lru_cache(None)(base['not_rejected'])
PRE=base['PRE']
T=base['T']
INITIAL=10**8

def floorlog(x):
    a,b=x.numerator,x.denominator
    t=a.bit_length()-b.bit_length()
    delta=a<(b<<t) if t>=0 else (a<<(-t))<b
    return t-int(delta)

def ceillog(x):
    return -floorlog(1/x)

def v2(x):return (x&-x).bit_length()-1

@lru_cache(None)
def sigma_p(p,e):
    return (p**(e+1)-1)//(p-1)

def discrete(l,h,Z):
    dl=2-h;dh=2-l
    if dh<=0:return False
    amin=max(61,ceillog(F(2*(Z-1),27*Z)/dh))
    if dl<=0:
        return True
    amax=floorlog(F(2,27)/dl)
    if amax<amin:
        return False
    if amax-amin>64 or amax>4096:return True
    return any(not_rejected(27*2**a-1) for a in range(amin,amax+1))

def fixed_bits(ps,fixed,es,K):
    r=min([K]+[v2(p*p-1) for p in ps if p not in fixed])
    m=1<<r
    f=1
    for p in fixed:
        f=f*pow(p,es[p],m)%m
    return f==1

def bit_cut(C):
    out=[]
    for c in range(4):
        x=2*3**c
        while x<=C:x*=2
        out.append(v2(x)+1)
    return min(60,*out)

def stage(boxes,B,C,stop_depth=240):
    M,S=grid(B,C)
    tail=1/(1-S);K=bit_cut(C)
    suffix=[F(1)]*(len(M)+1)
    for j in range(len(M)-1,-1,-1):
        suffix[j]=suffix[j+1]*val(M[j])
    stats=Counter()
    keep=[]
    def height(l,h,Z,ps,prod_ps,ee,fixed,k):
        stats['height']+=1
        if l>=2 or h*tail<=T:
            stats['outside']+=1;return
        if not discrete(l,h*tail,Z):
            stats['discrete']+=1;return
        if not fixed_bits(ps,fixed,ee,K):
            stats['dyadic']+=1;return
        remaining=ps-fixed
        if not remaining or k>=stop_depth:
            keep.append((l,h,ps,{},ee,fixed));return
        disp={p:val(p)-val(p,ee[p]) for p in remaining}
        p=max(disp,key=lambda p:(disp[p],-p))
        if disp[p]<=S/64:
            keep.append((l,h,ps,{},ee,fixed));return
        e=ee[p];a=e+2;old=val(p,e)
        while gcd(sigma_p(p,a),prod_ps)!=1:a+=2
        height(l,h*old/val(p),Z,ps,prod_ps,ee,fixed|{p},k+1)
        height(l*val(p,a)/old,h,Z*p**(a-e),ps,prod_ps,ee|{p:a},fixed,k+1)

    def leaf(h,ps,es,fixed):
        P=prod(ps)
        ee=es.copy()
        for p in sorted(ps):
            a=ee[p]
            if p in fixed:
                if gcd(sigma_p(p,a),P)!=1:
                    stats['fixed_cross']+=1;return
            else:
                while gcd(sigma_p(p,a),P)!=1:a+=2
                ee[p]=a
        l=prod(val(p,ee[p]) for p in ps)
        Z=prod(p**ee[p] for p in ps)
        height(l,h,Z,ps,P,ee,fixed,0)

    def supports(i,l,h,ps,ee,fixed):
        stats['support']+=1
        if l>=2 or h*suffix[i]*tail<=T:return
        if i==len(M):
            leaf(h,ps,ee,fixed)
            return
        p=M[i]
        supports(i+1,l,h,ps,ee,fixed)
        supports(i+1,l*val(p,2),h*val(p),ps|{p},ee|{p:2},fixed)
    for (l,h,ps,bads,ee,fixed) in boxes:
        supports(0,l,h,ps,ee,fixed)
    print('step',C.bit_length()-1,'old',len(boxes),'new_slots',M,'tail_mass',S,'bits',K,'stats',dict(stats),'retained',len(keep),flush=True)
    if keep:
        print('rank',min(len(v[2]) for v in keep),max(len(v[2]) for v in keep), 'forced',sorted(reduce(set.intersection,(set(v[2]) for v in keep))),flush=True)
        for v in keep[:2]:
            print('sample',sorted(v[2]),'fixed',dict(sorted((p,v[4][p]) for p in v[5])),flush=True)
    return keep

def main():
    menu,S=PRE['make_unrestricted_menu']();boxes=[]
    PRE['solve'](menu,T,S,boxes=boxes)
    B=INITIAL
    for A in (map(int,sys.argv[1:]) if len(sys.argv)>1 else [62,82]):
        C=2**A
        assert C>B
        boxes=stage(boxes,B,C)
        B=C
        if not boxes:
            print('all boxes excluded without a bound on u',flush=True)
            break
    return boxes

if __name__=="__main__":
    result=main()
    if sys.argv[1:] in ([],["62","82"]):
        assert not result
