"""Verify listed abundance and divisor omissions. Coverage is a separate claim."""
import sys, json
from math import isqrt, prod
from pathlib import Path
x=json.loads(Path(sys.argv[1]).read_text())
seen=set()
for row in x['certificates']:
    n=int(row['n']); pairs=row['factors']; omitted=[int(d) for d in row['omitted']]
    assert n not in seen
    seen.add(n)
    assert all(p>=3 and a>=1 and all(p%d for d in range(2,isqrt(p)+1)) for p,a in pairs)
    assert len({p for p,a in pairs})==len(pairs)
    assert prod(p**a for p,a in pairs)==n
    si=prod((p**(a+1)-1)//(p-1) for p,a in pairs)
    block_sums=[(p**(a+1)-1)//(p-1) for p,a in pairs]
    assert sum(bool(v & (v-1)) for v in block_sums)==2
    assert si==int(row['sigma']) and si>2*n
    assert len(set(omitted))==len(omitted) and all(0<d<n and n%d==0 for d in omitted)
    assert sum(omitted)==si-2*n
    for p,a in pairs:
        f=(p**(a+1)-1)//(p-1)
        assert (si//f)*(f-p**a)<2*(n//p)
print(len(seen),'distinct primitive abundant entries semiperfect; largest',max(seen))
