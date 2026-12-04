"""Reconcile independently parsed rows and check every stored divisor certificate."""
from fractions import Fraction
from pathlib import Path
import json

root=Path(__file__).resolve().parent
rfile=root/'mordell-primitive-window-1001-10000.json'
if not rfile.exists():rfile=root.parent/'nonexistence'/rfile.name
reference=json.loads(rfile.read_text())
native={ (r['b'],r['j']):r for r in map(json.loads,(root/'outer-director.jsonl').read_text().splitlines()) }
assert reference['counts']['open']==0
assert len(native)==len(reference['slopes'])==5691
assert set(native)=={(b,j) for b,j,*_ in reference['slopes']}
rows=cuts=0
for b,j,points,counts,pending in reference['slopes']:
    r=native[b,j]
    assert sorted(r['points'])==sorted(points) and not pending
    for k,x,y in points:
        assert x>0 and y>0 and 1001<=abs(k)<=10000 and y*y-x**3==k
        assert Fraction(2*abs(k),min(x**3,y*y))==Fraction(j,b)
        rows+=1
    if r['status']=='parity or primitive abundance':
        assert b%2==0 or 3*j>=2*b
        continue
    assert r['status']=='examined' and r['pending']==0 and not r['leaves']
    for d,w in r['cuts'].items():
        d=int(d)
        assert len(w)==len(set(w)) and sum(w)==j*d and all(0<x<b*d and b*d%x==0 for x in w)
        cuts+=1
assert rows==5737
print('Outer window:',rows,'positive-coordinate entries;',len(native),'distinct slopes;',cuts,'stored scaled certificates; unresolved 0')
