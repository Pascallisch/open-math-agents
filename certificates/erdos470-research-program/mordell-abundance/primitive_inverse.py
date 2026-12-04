"""Invert the Mordell slopes for least odd weird candidates, with an explicit per-slope budget."""
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
import json
import runpy
import subprocess
import sys

core = runpy.run_path(str(Path(__file__).with_name('mordell_scale.py')))
factors, records = core['factors'], core['records']


def source_slopes(prefix, limit):
    assert 1 <= limit <= 10**6
    slopes = {}
    for sign in ('p','n'):
        pdf = f'{prefix}-{sign}1.pdf'
        text = subprocess.check_output(['pdftotext','-layout',pdf,'-']).decode()
        for k, points in records(text):
            if abs(k) > limit:
                break
            for x,y in points:
                if min(x,y)<=0:
                    continue
                assert y*y == x**3+k
                c = x**3 if k>0 else y*y
                t = Fraction(2*abs(k),c)
                slopes.setdefault((t.denominator,t.numerator),[]).append((k,x,y))
    return slopes


def omission(b,j):
    if b%2==0 or b==1 or j<=0 or j>10000:
        return None
    ds = [d for d in range(1,min(b,j+1)) if b%d==0]
    sums = {0:()}
    for d in ds:
        for v,w in list(sums.items()):
            if v+d<=j and v+d not in sums:
                sums[v+d] = w+(d,)
        if j in sums:
            return sums[j]
    return None


def examine(b,j,budget):
    cert = omission(b,j)
    if cert:
        return dict(status='all multiples certified', b_omission=cert)
    if b%2==0 or b==1:
        return dict(status='impossible denominator')
    count = 0
    stack = [(Fraction(2*b+j,b),1)]
    leaves = []
    while stack and count < budget:
        target,n = stack.pop()
        count += 1
        if target==1:
            h=n//b
            leaf=[n,None]
            for d in range(1,min(h,10000//j)+1):
                if h%d==0:
                    w=omission(b*d,j*d)
                    if w:
                        omitted=[coin*(h//d) for coin in w]
                        assert sum(omitted)==h*j and all(n%coin==0 and coin<n for coin in omitted)
                        leaf=[n,omitted]
                        break
            leaves.append(leaf)
            continue
        if target<1 or (target>=2 and n>1):
            continue
        v=target.denominator
        if v==1 or v%2==0 or gcd(v,n)>1:
            continue
        f=factors(v)
        if any(j*((p**(e+1)-1)//(p-1)-1)>=2*b for p,e in f):
            continue
        p,e=max(f,key=lambda z:z[0])
        a=p**e
        while True:
            sig=(a*p-1)//(p-1)
            if j*(sig-1)>=2*b:break
            residual=target*Fraction(a,sig)
            if residual<1:break
            stack.append((residual,n*a))
            a*=p
    return dict(status='bounded' if stack else 'exhausted',nodes=count,remaining=len(stack),leaves=leaves)


if __name__=='__main__':
    prefix,limit,budget,path=sys.argv[1:]
    counts=Counter()
    with open(path,'x') as out:
        for (b,j),points in sorted(source_slopes(prefix,int(limit)).items()):
            result=examine(b,j,int(budget))
            print(json.dumps(dict(b=b,j=j,points=points,**result)),file=out,flush=True)
            counts[result['status']]+=1
    print(dict(counts))
