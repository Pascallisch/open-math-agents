"""Match every point and slope across the two independent primitive censuses."""
from pathlib import Path
from fractions import Fraction
import json

root=Path(__file__).resolve().parent
main={ (r['b'],r['j']):r for r in map(json.loads,(root/'primitive1000.jsonl').read_text().splitlines()) }
rescued={ (r['b'],r['j']):r for r in map(json.loads,(root/'forced-scale.txt').read_text().splitlines()) }
external=root/'mordell-primitive-window-1000.json'
if not external.exists():
    external=root.parent/'nonexistence'/external.name
other=json.loads(external.read_text())
assert len(other['slopes'])==len(main)==921 and other['counts']['open']==0
assert {(b,j) for b,j,*_ in other['slopes']}==set(main)
assert {k for k,r in main.items() if r['status']=='bounded'}==set(rescued)
points=leaves=0
for b,j,pts,counts,unresolved in other['slopes']:
    row=main[b,j]
    assert not unresolved and sorted(pts)==sorted(row['points'])
    for k,x,y in pts:
        assert x>0 and y>0 and y*y-x**3==k and 0<abs(k)<=1000
        assert Fraction(j,b)==Fraction(2*abs(k),min(x**3,y*y))
        points+=1
    if 'b_omission' in row:
        w=row['b_omission']
        assert len(w)==len(set(w)) and sum(w)==j and all(b%coin==0 and 0<coin<b for coin in w)
    for n,w in row.get('leaves',[]):
        assert n%b==0 and len(w)==len(set(w)) and sum(w)==j*(n//b) and all(n%coin==0 and 0<coin<n for coin in w)
        leaves+=1
    if (b,j) in rescued:
        residual=rescued[b,j]
        assert residual['pending']==0 and not residual['leaves']
        for d,coins in residual['cuts'].items():
            d=int(d)
            assert len(coins)==len(set(coins)) and sum(coins)==j*d and all(b*d%coin==0 and 0<coin<b*d for coin in coins)
assert points==967 and leaves==4
print('Signs combined:',points,'positive coordinate rows;',len(main),'distinct slopes;',len(rescued),'refinements;',leaves,'explicit terminal omissions; unresolved 0')
