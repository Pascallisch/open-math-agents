"""Check exactly the five claimed fixed-F lifts without big divisor-sum bitsets."""
from pathlib import Path
from math import isqrt
import runpy
func=runpy.run_path(str(Path(__file__).with_name('layer-automaton.py')))
merge,sums=func['merge'],func['sums']
H=906465;F=92
ds=sorted({u for d in range(1,isqrt(H)+1) if H%d==0 for u in (d,H//d)})
M=sum(ds);s=M-H;P=sums(ds[:-1]);Y=sums(ds)
assert any(a<=F<=s-F<=b for a,b in P)
for q in (786803,786823,786833,786859,786881):
    assert s-2*F+1<q<=s and H%q and all(q%d for d in range(2,isqrt(q)+1))
    C=M//(q-1);S1=M+q*s;cut=q*(F+C)
    assert C==2
    assert H+F<=2*q<=H+s-2*F+1 and q>=H-s+2*F-1
    assert (S1-2*F+2)*q>=M+1 and S1-F>=cut-1
    assert q*(s-F+1)-1>=S1//2
    fr=merge([(a+q*j,b+q*j) for u,v in P for j in range(u,min(F+C-1,v)+1) for a,b in Y] + [(cut,cut)])
    assert any(a<=F<=cut<=b for a,b in fr)
    holes=[x for x in range(F) if not any(a<=x<=b for a,b in Y)]
    assert holes==[2,14,17,70,73,85,88,91]
    print(q,'existing cap',s-2*F+1,'fixed anchor',F,'holes',holes)
