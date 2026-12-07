"""Physical exterior-row repair using the squarefree kernel guaranteed in h."""
from importlib.util import module_from_spec,spec_from_file_location
from pathlib import Path
import argparse
from collections import Counter
from math import gcd,prod

spec=spec_from_file_location('primary',Path(__file__).with_name('primitive-denominator.py'))
primary=module_from_spec(spec)
spec.loader.exec_module(primary)


def weight_sums(coins,limit):
    bits=1
    for c in coins:
        if c<=limit:
            bits|=bits<<c
    return bits&((1<<(limit+1))-1)


def repair(a,p,q):
    r=prod(t for t,e in primary.factors(a) if e%2)
    assert r>1
    total=(a-1)*r
    upper=total//p
    coins=[d for d in primary.divisors(a*r) if d<=upper]
    bits=weight_sums(coins,upper)
    inv=pow(p,-1,r)
    for y in range(total//q+1):
        if not ((bits>>y)&1):
            continue
        x=-q*y*inv%r
        subtotal=p*x+q*y
        if subtotal<2*r or subtotal>total or not ((bits>>x)&1):
            continue
        return r,x,y,subtotal//r


def main():
    arg=argparse.ArgumentParser();arg.add_argument('limit',type=int);args=arg.parse_args()
    counts=Counter()
    examples=[]
    for a,p,q in primary.scalar_rows(args.limit):
        counts['formal']+=1
        witness=repair(a,p,q)
        if witness:
            counts['fixed kernel repair']+=1
            if not witness[0]%5:
                counts['with 5 in kernel']+=1
            elif len(examples)<8:
                examples.append((a,p,q,witness))
    print('through',args.limit,sorted(counts.items()))
    print('first non-5 repairs',examples)


if __name__=='__main__':
    main()
