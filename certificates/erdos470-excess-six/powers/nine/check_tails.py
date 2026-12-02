"""Reconcile every fifth-prime branch in the independent final-tail transcripts."""
import ast
from collections import Counter
from math import prod
from pathlib import Path
import re

DIRECTORY=Path(__file__).resolve().parent
FIFTHS={43,67,73,79,103,109,127,157,163}

def load(name):
    header,*lines=(DIRECTORY/name).read_text().splitlines()
    if 'X cap' in header:
        assert '259051623744979879808856747740135424012' in header
    assert set(ast.literal_eval(header[header.index('['):]))==FIFTHS
    rows={}
    for line in lines:
        m=re.fullmatch(r'fifth (\d+) exponents (\d+) (\d+) counts (\{.*\}) ordered completions 0',line)
        p,lo,hi=map(int,m.groups()[:3]);counts=Counter(ast.literal_eval(m[4]))
        assert p not in rows
        rows[p]=lo,hi,counts
    assert set(rows)==FIFTHS
    return rows

def main():
    first=load('tails_product.txt');second=load('tails_sum.txt');upper=load('tails_upper.txt')
    assert 3**80<=259051623744979879808856747740135424012<3**81
    total=Counter();extra=Counter()
    for p in sorted(FIFTHS):
        assert first[p][:2]==second[p][:2]==(2,80)
        assert first[p][2]['pq']==second[p][2]['pq']
        U=prod((7,19,23,31,p))
        for r in (4,3,2,1):U=4*r*U**2
        lo,hi,spare=upper[p]
        assert lo==81 and 3**hi<=2**9*U+12<3**(hi+1)
        total+=first[p][2];extra+=spare
    print('all',len(FIFTHS),'fifth-prime possibilities; matched (exponent,p,q)',total['pq'])
    print('extra (exponent,p,q) under independent coarse exponent caps',extra['pq'])
    print('ordered integer completions',0)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()
