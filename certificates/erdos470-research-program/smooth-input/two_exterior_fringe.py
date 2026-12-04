"""Proper-divisor omissions below the central interval in the two-exterior proof."""
from collections import Counter
from math import gcd, prod
from pathlib import Path
import contextlib, io, runpy, sys

here = Path(__file__).resolve().parent
source = here / 'smooth-two-exterior-threshold.py'
if not source.is_file():
    source = here.parent / 'literature' / source.name
with contextlib.redirect_stdout(io.StringIO()):
    threshold = runpy.run_path(str(source))
P = threshold['m'].PRIMES

def necessary_core(exponents, free, target):
    # Gcd(H, sigma(p^e)) must divide E for each exact prime power in N.
    # At odd excess every exponent of an odd N must be even.
    minimum = list(exponents)
    for i, e in enumerate(minimum):
        p=P[i]
        if target % 2 and e%2:
            if i not in free:
                return None
            minimum[i] += 1
    core = prod(p**e for p,e in zip(P,minimum))
    step = 2 if target % 2 else 1
    for i, e in enumerate(minimum):
        p=P[i]
        while target % gcd(core, (p**(e+1)-1)//(p-1)):
            if i not in free:
                return None
            e += step
            # A lower bound alone suffices for the subset-sum certificate.
            if p**e >= core * (target+1):
                break
        minimum[i]=e
    return prod(p**e for p,e in zip(P,minimum))

def covered(core,target):
    mask = (1 << (target+1)) - 1
    bits=1
    for d in range(1,min(target,core-1)+1):
        if core%d==0:
            bits=(bits | bits<<d)&mask
    return bits>>target

def scan():
    counts=Counter(); seen=set(); examples={}
    for bound,fringe,gap,(_,exponents,free) in threshold['out']:
        for E in range(1,fringe):
            core=necessary_core(exponents,free,E)
            if core is not None and not covered(core,E):
                counts[E]+=1; examples.setdefault(E,tuple(exponents));seen.add(tuple((exponents,free)))
                if '--show' in sys.argv and E>=50:
                    print(E, core, exponents, tuple(P[i] for i in free))
    print('possible excesses and counts of interval boxes',sorted(counts.items()))
    print('union of boxes',len(seen))
    print('largest surviving excess',max(counts))
if __name__ == '__main__':
    scan()
