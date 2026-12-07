import json
from pathlib import Path
def rows(p):
    r=json.loads(Path(p).read_text())
    for x in r:x.pop('ms')
    return r
d=rows('rank13-square-census-audit.out')
a=rows('reproduced-census.out')
assert a==d
S={k:sum(x['count'][k] for x in a) for k in a[0]['count']}
p={k:sum(int(x['positions'][k]) for x in a) for k in a[0]['positions']}
assert len(a)==22 and all(not x['hits'] for x in a)
assert S['pairs']==7235 and S['thirds']==1989529 and p=={'direct':104524037,'inverse':15041}
print('All 22 per-seed and per-first records match except wall times.')
print(S)
print(p)
B=3*10**34
assert 105*13**23*11**7>B
assert 2*B**2*(B-2)**3>485*10**170
print('exact seed-height bound and size conversion checked')
