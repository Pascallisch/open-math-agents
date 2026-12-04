"""Necessary tests for primitive odd weird inputs of a given reduced index.

Census intervals are on the published signed Mordell parameter, with no bound
on the actual number or its excess. Unresolved slopes stay explicitly open.
"""
from collections import Counter
from functools import lru_cache
from math import gcd, lcm, prod
from pathlib import Path
import argparse
import json
import re

from sympy import factorint, integer_nthroot, isprime


@lru_cache(None)
def factor(n):
    result = {int(p): int(e) for p, e in factorint(n).items()}
    assert prod(p**e for p, e in result.items()) == n
    assert all(p < 2**64 and isprime(p) for p in result)
    return result


def geom(p, e):
    return (p**(e+1)-1)//(p-1)


def all_divisors_with_cap(fac, cap):
    divisors = [1]
    for p,e in fac.items():
        old = divisors.copy()
        power = 1
        for _ in range(e):
            power *= p
            if power > cap:
                break
            divisors.extend(d*power for d in old if d*power <= cap)
    return divisors


def sum_present(fac, target):
    # A resource cutoff skips this optional sufficient test.
    if target > 50000:
        return False
    mask = (1 << (target+1))-1
    reachable = 1
    for d in sorted(all_divisors_with_cap(fac,target)):
        reachable |= (reachable<<d)&mask
        if reachable>>target:
            return True
    return False


def supplied_blocks(r, j, u, max_m):
    # For S_e(q)=r*m the exact root q is floor((r*m)^(1/e)).
    # Indeed q^e <= S_e(q) < (q+1)^e for e>=2.
    max_multiplier = (u-1)//(r*j)
    if max_multiplier > max_m:
        return None
    result = []
    for m in range(1,max_multiplier+1):
        n = r*m
        e = 1
        while geom(3,e) <= n:
            if e==1:
                q=n-1
            else:
                q=int(integer_nthroot(n,e)[0])
            if q>2 and q%2 and geom(q,e)==n and isprime(q):
                result.append((q,e))
            e+=1
    return result


def classify(b, j, max_m):
    assert gcd(b,j)==1 and j>0 and b>0 and b%2
    u=2*b+j
    if j>=b:
        return 'relative excess', []
    cert=[]
    multiple=b
    exact={}
    two_budget=(u & -u).bit_length()-1
    for stage in range(30):
        old=(multiple, tuple(sorted(exact.items())))
        ff=factor(multiple)
        if j%2:
            multiple*=prod(p for p,e in ff.items() if e%2)
            ff=factor(multiple)
        if sum_present(ff, j*(multiple//b)):
            return ('base omission' if multiple==b else 'scaled omission'),cert
        vsigma=0
        for p,lo in ff.items():
            if p in exact and lo>exact[p]:
                return 'wrong forced exponent',cert
            if j*(geom(p,lo)-1)>=2*b:
                return 'power above deletion limit',cert
            hi=lo
            while j*(geom(p,hi+1)-1)<2*b:
                hi+=1
            if hi==lo:
                exact[p]=lo
        sigma=prod(geom(p,e) for p,e in ff.items())
        if sigma>=2*multiple or sigma*b>=u*multiple:
            if sigma*b==u*multiple:
                # Equality forces N=multiple by strict multiplicative index monotonicity.
                # If the optional omission cutoff skipped E, do not close the row.
                return 'exact control needs omission',cert
            return 'abundance of required divisor',cert
        sigma_fixed=prod(geom(p,e) for p,e in exact.items())
        if (sigma_fixed & -sigma_fixed).bit_length()-1 > two_budget:
            return 'binary valuation',cert
        multiple=lcm(multiple,b*(sigma_fixed//gcd(sigma_fixed,u)))
        for r,required in sorted(factor(u).items(),reverse=True):
            blocks=supplied_blocks(r,j,u,max_m)
            if blocks is None:
                continue
            candidates={}
            for q,e in blocks:
                if q in exact and exact[q]!=e:
                    continue
                if ff.get(q,0)>e or (j%2 and e%2):
                    continue
                z=geom(q,e)
                if (z & -z).bit_length()-1>two_budget:
                    continue
                w=0
                while z%r==0:
                    z//=r
                    w+=1
                candidates.setdefault(q,[]).append((e,w))
            capacity={q:max(v for e,v in choices) for q,choices in candidates.items()}
            cap=sum(capacity.values())
            if cap<required:
                cert.append([r,required,cap,sorted([q,list(c)] for q,c in candidates.items())])
                return 'insufficient output prime capacity',cert
            for q,upper in capacity.items():
                if cap-upper>=required:
                    continue
                feasible=[e for e,w in candidates[q] if cap-upper+w>=required]
                multiple=lcm(multiple,q**min(feasible))
                if len(feasible)==1:
                    exact[q]=feasible[0]
        if (multiple,tuple(sorted(exact.items())))==old:
            return 'open',cert
    return 'open at iteration limit',cert


def run(low,high,max_m,out):
    counts=Counter()
    slopes={}
    controls=[]
    for sign,sym in [(1,'p'),(-1,'n')]:
        curve_file=Path(f'/tmp/e470-scout-mordell-{sym}1.txt')
        tokens=(int(m.group()) for m in re.finditer(rb'-?\d+',curve_file.read_bytes()))
        for val in tokens:
            k=val*sign
            if k>high:
                break
            degree=next(tokens)
            for i in range(degree):
                x,y=next(tokens),next(tokens)
                assert y*y-x**3==val
                if k<=low or x<=0 or y<=0:
                    continue
                C=x**3 if sign==1 else y*y
                g=gcd(C,2*k)
                b,j=C//g,2*k//g
                if b%2==0:
                    continue
                pair=(b,j)
                if pair not in slopes:
                    status,trace=classify(b,j,max_m)
                    slopes[pair]=(status,trace,[[sign*k,x,y]])
                    counts[status]+=1
                    if status=='insufficient output prime capacity' and len(controls)<10:
                        controls.append([b,j,trace])
                else:
                    slopes[pair][2].append([sign*k,x,y])
    payload={'k': [low+1,high], 'max_output_quotient':max_m,'slope_counts':dict(counts),
             'output_controls':controls,
             'unresolved': [[b,j,points] for (b,j),(s,_,points) in sorted(slopes.items()) if s.startswith('open') or 'needs' in s]}
    out.write_text(json.dumps(payload,indent=1)+'\n')
    print('distinct odd-denominator slopes',len(slopes),dict(counts),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('low',type=int);parser.add_argument('high',type=int)
    parser.add_argument('out',type=Path);parser.add_argument('--max-m',type=int,default=64)
    a=parser.parse_args()
    run(a.low,a.high,a.max_m,a.out)
