"""Audit each frozen omission directly, then match overlapping prior smooth certificates."""
import gzip, json, sys
from collections import Counter
from math import prod, isqrt
from pathlib import Path
rows=json.loads(Path(sys.argv[1]).read_text())
smooth={int(line.split(maxsplit=1)[0]) for line in gzip.open(sys.argv[2], 'rt')}
counts=Counter()
failed=[]
shared=0
seen=set()
for item in rows:
    bases=item['primes']
    es=item['exponents']
    n=item['number']
    assert len(bases)==len(es) and bases==sorted(set(bases))
    assert all(b>=3 and all(b%j for j in range(2,isqrt(b)+1)) for b in bases)
    assert n==prod(b**e for b,e in zip(bases,es)) and n not in seen
    seen.add(n)
    divs=[1]
    for p,e in zip(bases,es):
        divs=[d*p**j for d in divs for j in range(e+1)]
    s=sum(divs)
    E=s-2*n
    omitted=item['omitted']
    assert E==item['excess'] and E>=0 and len(set(omitted))==len(omitted)
    assert all(x<n and n%x==0 for x in omitted) and sum(omitted)==E
    for p in bases:
        m=n//p
        assert sum(d for d in divs if m%d==0)<2*m
    left=E
    for d in sorted(divs,reverse=True):
        if d<n and d<=left:left-=d
    if left: failed.append(n)
    if max(bases)<=47:
        assert n in smooth
        shared+=1
    counts[len(bases)]+=1
assert dict(counts)=={3:8,4:576} and len(failed)==58 and 1575 in failed
print('rank counts',dict(counts),'greedy failures',len(failed),'in prior 47-smooth certificate',shared)
