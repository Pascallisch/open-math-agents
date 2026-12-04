"""Verify all the finitely many small b certificates without a factorization package."""
from pathlib import Path
import json
from fractions import Fraction

A = 3**17
U = 129140227 * 256572153302107 * 225205396855537107298933866373
rows = json.loads(Path(__file__).with_name('violette-finite.json').read_text())
assert sorted(rec['b'] for rec in rows)==list(range(17,50))
even=0
for rec in rows:
    b=rec['b']
    reduced=Fraction(4*(A-1)*3**(b-17),3**(b+1)-1)
    assert reduced.denominator==rec['B']
    if rec.get('reason')=='even':
        assert rec['B']%2==0
        even+=1
        continue
    f,t=rec['f'],rec['t0']
    assert f>0 and reduced.denominator%f==0 and 0<=t<=b-17
    normalized=3**(17+t)*f*129140227
    entries=[d*3**i for d,i in rec['coins']]
    assert len(entries)==len(set(entries)) and all(0<c<normalized and normalized%c==0 for c in entries)
    assert sum(entries)==2*f*3**t
print('small exponent cases',len(rows),'even-denominator exclusions',even,'verified subsets',len(rows)-even)
