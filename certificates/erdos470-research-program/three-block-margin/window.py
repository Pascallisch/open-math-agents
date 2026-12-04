"""Certify an infinite divisor grid by expansion from a finite interval."""
from math import isqrt
from pathlib import Path
import ast, json, sys

def divisors(n):
    low=[x for x in range(1,isqrt(n)+1) if n%x==0]
    return sorted(set(low+[n//x for x in low]))

def certificate(h,p,top):
    ds=divisors(h);base=1
    for b in ds:base|=base<<b
    D=[d for d in range(base.bit_length()) if base>>d&1]
    minima=[next((d for d in D if d%p==r),None) for r in range(p)]
    if None in minima:
        return {'h':h,'p':p,'status':'infinite','missing_residue':minima.index(None)}
    bits=1;mask=(1<<(top+1))-1
    for b in ds:
        v=b
        while v<=top:
            bits=(bits|bits<<v)&mask
            v*=p
    f=(mask^bits).bit_length()
    # n - d_r is divisible by p.  For n>top, it suffices to check the
    # first n in each residue reaches p*f+d_r to get all n by strong induction.
    threshold=max(p*f+d-p for d in minima)
    result={'h':h,'p':p,'top':top,'status':'cofinite' if top>=threshold else 'pending'}
    if result['status']=='cofinite':result.update(conductor=f,threshold=threshold)
    return result

def main():
    pairs=json.loads(Path(sys.argv[1]).read_text())
    tops=list(map(int,sys.argv[2:]))
    for h,p in pairs:
        for b in tops:
            row=certificate(h,p,b)
            if row['status']!='pending':break
        print(json.dumps(row),flush=True)
if __name__=='__main__':
    main()
