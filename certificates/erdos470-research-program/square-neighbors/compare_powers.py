"""Compare the independent search and validate each subset-sum certificate."""
import json
from pathlib import Path
import sys

primary=json.loads(Path(sys.argv[1]).read_text())
rows=primary['solutions']
expected=sorted((r['a'],r['eps'],r['q'],r['e'],r['x'],r['E']) for r in rows)
observed=sorted(tuple(map(int,line.split())) for line in Path(sys.argv[2]).read_text().splitlines())
assert observed==expected
for r in rows:
    subset=r['subset']
    assert r['x']**2-1==r['N'] and r['x']+r['eps']==r['a']*r['q']**r['e']
    assert subset is not None and len(set(subset))==len(subset) and sum(subset)==r['E']
    assert all(0<d<r['N'] and r['N']%d==0 for d in subset)
print('Verified',len(rows),'decompositions; distinct inputs and excesses',sorted({(r['N'],r['E']) for r in rows}))
