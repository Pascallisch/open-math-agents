"""Construct all strictly primitive exact cores over the generated two-singleton slopes."""
from collections import Counter
from functools import cache
from math import gcd, prod, isqrt
from sympy import factorint, divisors, isprime
import json
import sys


@cache
def fa(n):
    return {int(p): int(g) for p,g in factorint(n).items()}


def geom(p,e):
    return (p**(e+1)-1)//(p-1)


def formal_inputs(cap):
    for a in range(7,cap+1,4):
        if a % 3 == 0:
            continue
        s = 2*a-3
        norm = s*s+3*(a-2)
        for d in divisors(norm):
            d = int(d)
            if d*d >= norm:
                break
            b = norm//d
            if (s+d)%3 or (s+b)%3:
                continue
            p, q = (s+d)//3, (s+b)//3
            if not (a+2 <= p < q < 2*a and gcd(a,p*q)==1 and isprime(p) and isprime(q)):
                continue
            assert a*(2*p+2*q+1) == 3*p*q+3*p+3*q+2
            yield a,p,q


def solve(a,p,q,counts, numerator=None):
    target = 2*a-3 if numerator is None else numerator
    hits=[]
    max_block = (2*a*p*q-1)//(a-1) + 1
    def descend(u,v,vf,selected):
        counts['nodes']+=1
        if v==1:
            if u==1:
                hcore=prod(r**g for r,g in selected.items())
                assert hcore % a == 0 and prod(geom(r,g) for r,g in selected.items())*a == target*hcore
                hits.append((a,p,q,hcore,dict(selected)))
            return
        if u <= v or any(r in selected or r in (p,q,2) for r in vf):
            counts['incompatible residual']+=1
            return
        floor_n=floor_s=1
        for r,g in vf.items():
            height=g+(g%2)
            sig=geom(r,height)
            if sig>max_block:
                counts['forced block exceeds cap']+=1
                return
            floor_n*=r**height
            floor_s*=sig
        if floor_s*v > floor_n*u:
            counts['square floor exceeds target']+=1
            return
        r=max(vf)
        height=vf[r]+vf[r]%2
        while geom(r,height)<=max_block:
            s=geom(r,height)
            numerator=u*r**height
            denominator=v*s
            g=gcd(numerator,denominator)
            new_u,new_v=numerator//g,denominator//g
            new_factors={}
            for k in (set(vf)|set(fa(s))):
                if new_v%k:
                    continue
                rest=new_v; exponent=0
                while rest%k==0:
                    rest//=k; exponent+=1
                new_factors[k]=exponent
            assert prod(b**j for b,j in new_factors.items())==new_v
            selected[r]=height
            descend(new_u,new_v,new_factors,selected)
            del selected[r]
            height+=2
    descend(target,a,fa(a),{})
    return hits


if __name__=='__main__':
    cap = int(sys.argv[1]) if len(sys.argv)>1 else 10000
    control=solve(61,101,103,Counter(),numerator=97)
    assert (3*13*61)**2 in [row[3] for row in control]
    cs=Counter(); hits=[]; first=[]
    for row in formal_inputs(cap):
        cs['formal tuples']+=1
        if len(first)<10: first.append(row)
        hits.extend(solve(*row, cs))
    print(json.dumps(dict(cap_a=cap,counts=dict(cs),first_formal=first,core_hits=hits),indent=2))
