"""Exact terminal primes in both neighbors of a square. Requires SymPy."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from math import prod
from sympy import factorint, isprime


def sigma(factors):
    return int(prod((p**(e+1)-1)//(p-1) for p,e in factors.items()))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('bound',type=int)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    if not 3<=args.bound<=300000:raise ValueError('deterministic 64-bit verification range')
    counts=Counter()
    hits=[]
    digest=sha256()
    largest=0
    for b in range(3,args.bound+1,2):
        base=factorint(b)
        if len(base)<2:continue
        sb=sigma(base)
        counts['cores']+=1
        for eps in (-1,1): # x+eps = b*r
            a=b+eps
            steps=[1]
            for p,k in factorint(a).items():
                steps=[t*p**e for t in steps for e in range(2*k+1+(p==2))]
            for t in sorted(steps):
                if t<4 or t%2:continue
                counts['even_divisors']+=1
                r=t-1
                if b%r==0:continue
                x=b*r-eps
                target,rem=divmod(2*x*x,sb*t)
                if rem or not isprime(r):continue
                counts['neighbor_divides']+=1
                companion=x-eps
                fac=factorint(companion)
                assert prod(p**e for p,e in fac.items())==companion and all(isprime(p) for p in fac)
                other=sigma(fac)
                largest=max(largest,x*x-1)
                digest.update(f'{b} {eps} {r} {x} {target} {other}\n'.encode())
                if other==target:
                    hits.append({'b':b,'eps':eps,'r':r,'x':x,'n':x*x-1})
                    print('CANDIDATE',hits[-1],flush=True)
    result={'limit':args.bound,'counts':dict(counts),'largest_tested_n_after_divisibility':largest,
            'sha256_rows':digest.hexdigest(),'hits':hits}
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(result)

if __name__=='__main__':main()
