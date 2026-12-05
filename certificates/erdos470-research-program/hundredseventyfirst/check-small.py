"""Explicit proper-divisor subset sum cross-check, including new gaps above height one."""
from itertools import product
from pathlib import Path
import runpy
solve=runpy.run_path(str(Path(__file__).with_name('layer-automaton.py')))['solve']
n=0;later=[]
for H,q in product(range(1,122,2),[3,5,7,11,13,17,19]):
    if not H%q:continue
    ds=[i for i in range(1,H+1) if H%i==0]
    for d in (1,2):
        claimed,example=solve(H,q,d)[2:]
        first=None
        for k in (1,2,3):
            full=sum(ds)*sum(q**j for j in range(k))+(sum(ds)-H)*q**k
            bits=1
            for j in range(k+1):
                for i in ds:
                    if j<k or i<H:bits|=bits<<(i*q**j)
            missing=(~bits)&((1<<(full+1))-1)
            if (missing&(missing>>d)) and first is None:first=k
            if claimed==k:assert not (bits>>example)&(1|(1<<d))
        assert first==(claimed if claimed is not None and claimed<=3 else None)
        if first and first>1:later.append((H,q,d,first,example))
        n+=1
print(n,'direct pair/spacing checks through height three')
assert (3,5,1,2,10) in later
print('higher-first-height controls:',later[:12])
