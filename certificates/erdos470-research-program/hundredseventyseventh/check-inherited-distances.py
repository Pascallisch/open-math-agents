"""Finite positive distance sets at any height of each marked initial q block."""
from pathlib import Path
from math import isqrt
import runpy
d=runpy.run_path(str(Path(__file__).parents[1]/'hundredseventythird/orbit-test.py'))
H,s,Z=d['H'],d['S'],d['Z']
offsets={158,164,166,172,176,184,188,202,206,208}
for q in range(786793,s+1):
    if any(q%i==0 for i in range(2,isqrt(q)+1)):continue
    A,T,K=d['singleton'](H,s,q,Z)
    assert min(A)>=2 and max(A)<=q+91
    assert not T or (min(T)>=0 and max(T)<=2*q+91)
    assert q-91>208
    diff={x-y for S in (A,T) for x in S for y in S if 0<x-y<=208}
    # Literal recurrence at initial heights independently checks the
    # small-distance separation in the argument.
    P=Z.copy()
    for _ in range(2):
        P=A|{q*y+t for y in P for t in T}
        p=sorted(P)
        seen={x-y for j,x in enumerate(p) for y in reversed(p[:j]) if x-y<=208}
        assert seen==diff
    print(q,'unruled difference offsets:',sorted(diff&offsets))
