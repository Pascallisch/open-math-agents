"""Print and verify a short omission certificate for every surviving odd number."""
from ast import literal_eval
from itertools import combinations
from pathlib import Path
from math import isqrt
import json

here = Path(__file__).resolve().parent
values = {}
orientations = {}
for sign in ('positive', 'negative'):
    raw = [line.split(maxsplit=6) for line in (here/f'{sign}.log').read_text().splitlines()]
    assert len(raw) == 10
    for row in raw:
        for n,e,f,x,y,k in literal_eval(row[6]):
            assert y*y == x**3 + k and 2*abs(k) == f*e
            assert n*f == (x**3 if k > 0 else y*y)
            values[n] = e
    reduced = (here/f'reduced-{sign}.txt').read_text().splitlines()
    assert len(reduced) == 11
    results = json.loads(reduced[-1])
    orientations[sign] = {row[0] for row in results}
    for n,e,a,d,k in results:
        assert 2*n*d == e*a
        values[n] = e
for n,e in sorted(values.items()):
    small = [i for i in range(1,isqrt(n)+1) if n%i == 0]
    proper = ({*small, *(n//i for i in small)}) - {n}
    assert sum(proper) == n+e
    candidates = sorted(d for d in proper if d <= e)
    witness = next(S for size in range(1,7) for S in combinations(candidates,size) if sum(S)==e)
    assert sum(proper-set(witness)) == n
    print(n, e, '+'.join(map(str,witness)))
print('Reduced positive, negative and union',len(orientations['positive']),len(orientations['negative']),len(set.union(*orientations.values())))
