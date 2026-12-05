"""Uncapped rank-three exact precursor test for 906465, all arithmetic rational."""
from math import isqrt,prod
from itertools import count
from fractions import Fraction as F
from hashlib import sha256
A,B=8633,8064
I=F(A,B)
Imin=I-F(1,B*17*19*23)
def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))
def eligible(q):
    return q>=17 and q not in (89,97) and prime(q)
def sat(q):
    return F(q,q-1)
def ceiling_search(qs,mode):
    seen=set()
    result=[]
    max_shell=0
    def rec(es,R):
        nonlocal max_shell
        if es in seen:return
        seen.add(es)
        assert R!=I
        free=tuple(i for i,e in enumerate(es) if not e)
        if R<I:
            if mode=='pair_bound':
                result.append(R)
            elif not free:
                result.append(es)
            return
        if not free:return
        def adjust(i,b):return 1-F(1,qs[i]**(b+1))
        for b in count(1):
            ex=R*prod(adjust(i,b) for i in free)
            assert ex!=I
            if ex>I:break
        max_shell=max(max_shell,b)
        for i in free:
            for e in range(1,b):
                rec(es[:i]+(e,)+es[i+1:],R*adjust(i,e))
    rec((0,)*len(qs),prod(sat(q) for q in qs))
    return result,max_shell
assert sat(47)**3<Imin
pairs=supports=corners=max_shell=0
side={}
digest=sha256()
for p in (17,19,23,29,31,37,41,43):
    a_support=a_corners=0
    for q in count(p+2,2):
        if sat(p)*sat(q)**2<=Imin:break
        if not eligible(q):continue
        lows,b=ceiling_search((p,q),'pair_bound')
        max_shell=max(max_shell,b)
        if not lows:continue
        rho=max(lows)
        cap=int(rho/(I-rho))+1
        if cap<=q:continue
        pairs+=1
        for r in range(q+2,cap+1,2):
            if sat(p)*sat(q)*sat(r)<=Imin:break
            if not eligible(r):continue
            a_support+=1
            esets,b=ceiling_search((p,q,r),'max_deficient')
            max_shell=max(max_shell,b)
            for es in sorted(esets):
                x=prod(z**e for z,e in zip((p,q,r),es))
                S=prod((z**(e+1)-1)//(z-1) for z,e in zip((p,q,r),es))
                d=A*x-B*S
                assert d>0 and d!=1,(p,q,r,es,d)
                a_corners+=1
                digest.update((','.join(map(str,(p,q,r,*es,d)))+'\n').encode())
    supports+=a_support; corners+=a_corners
    print(p,a_support,a_corners,flush=True)
print("pairs",pairs,"supports",supports,"deficient cover vectors",corners,"max common exponent",max_shell,
      "sha256",digest.hexdigest(),flush=True)
