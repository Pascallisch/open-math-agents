"""Cover 0, 1, 2 extra bases before a first interval failure, no height cap."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from math import prod,isqrt
import json,runpy

HERE=Path(__file__).resolve().parent
P=json.loads((HERE.parent/'hundredninetyninth/sole3-small-support-masks.json').read_text())['palette']
data=json.loads((HERE/'starter-profiles.json').read_text())
profiles=data['profiles']
exact_tail=runpy.run_path(str(HERE.parent/'hundredninetyninth/sole3-palette.py'))['tail']
assert not data['unresolved'] and len(profiles)==1990

def isprime_small(p):
    return p>=2 and all(p%i for i in range(2,isqrt(p)+1))

def shifted_smooth(p):
    x=p+1
    for r in (2,3):
        while x%r==0:x//=r
    return x==1 and p%2==1

@lru_cache(None)
def palette(n):
    out=[]
    u=2
    while u<=n+1:
        v=u
        while v<=n+1:
            p=v-1
            if p>5000 and isprime_small(p):out.append(p)
            v*=3
        u*=2
    return tuple(sorted(out))

def ceil(x):
    return (x.numerator+x.denominator-1)//x.denominator

def possible_last(h,s,L,C,counts):
    D=2*h-s
    assert D>0
    r0=max(L+1,s//D+1)
    lim=C*((h*r0+1).bit_length()+2)-(D*r0-s)
    slope=D-2*C/r0
    assert slope>0
    if lim<=0:return []
    # q must satisfy 0 <= q-r0 < lim/slope.  This also bounds
    # the variable logarithm for all q>=r0, not just the first integer.
    upper=r0+ceil(lim/slope)-1
    counts['last_initial_windows']+=1
    results=[]
    for q in range(r0,upper+1):
        if not shifted_smooth(q):
            continue
        if D*q-s>=C*((h*q+1).bit_length()+2):continue
        # A deterministic composite screen is enough. Retain all if too large.
        if q<10**8 and not isprime_small(q):continue
        results.append((q,D*q-s))
    return results

def main():
    from collections import Counter
    counts=Counter()
    r=[]
    for mask,(g,D,holes,n) in profiles.items():
        m=int(mask)
        ps=[p for j,p in enumerate(P) if m>>j&1]
        H=prod(ps);S=prod(p+1 for p in ps);d=2*H-S
        C=F(1500*D,499)
        assert (S-H-2*g+1)*500>499*H
        if d<=C*((H+1).bit_length()+2):
            assert S*exact_tail((499*H)//(500*D))<=2*H
            counts['zero_extra_exact_tail']+=1
        counts['zero_extra']+=1
        counts['one_extra']+=1
        r.extend((m,(q,),v) for q,v in possible_last(H,S,5000,C,counts))
        # For both new bases >=q1 >= 2+4*S/d, their total
        # index multiplier is at most 1/(1-2/q1). Thus deficiency
        # of H times their product U is >= d*U/2, too large.
        cutoff=ceil(2+F(4*S,d))
        U=5001**2
        assert F(d,2)*U>C*((H*U+1).bit_length()+2)
        assert F(d,2)>2*C/U
        counts['two_extra_roots']+=1
        for q1 in palette(cutoff-1):
            if d*q1<=S:continue # cannot occur before first abundance
            counts['two_extra_deficient_first']+=1
            r.extend((m,(q1,q2),v) for q2,v in possible_last(H*q1,S*(q1+1),q1,C,counts))
    print(dict(sorted(counts.items())))
    print('surviving local near-deficiency controls',len(r))
    print(r[:20])
    (HERE/'early-failure-survivors.json').write_text(json.dumps(r,separators=(',',':'))+'\n')
if __name__=='__main__':main()
