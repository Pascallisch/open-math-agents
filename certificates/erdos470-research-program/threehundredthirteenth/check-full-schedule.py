"""Exact checks of signed identities, transfer thresholds and closed profile cells."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy
import sympy as s

u,R,d,j,E,P,U=s.symbols('u R d j E P U')
# U is u^e and (u-1)P=U-1.
assert s.expand((j*U-(2*R-d)-E*(u-1))
 -(u-1)*(j*P-d-E)-(U-1-(u-1)*P)*j-(j-2*R+u*d))==0
print("signed terminal identity checked symbolically")

n=0
for k in range(1,26):
 for m in range(2,26):
  v=k-1+Q(1,m)
  C=(m-1)*v
  assert m*v==1+m*(k-1)
  assert m*v-v==C==(m-1)*v
  assert C-(m*k-1)==3-m-k-Q(1,m)<0
  n+=1
print(n,"exact balance and prefix-error profiles")

f=runpy.run_path(str(Path(__file__).resolve().parent.parent/'threehundredsixth'/'exact-three-polytope.py'))
cells={}
trials=0
for a in product(range(2,35,2),repeat=3):
 if sum(a)>38:continue
 for order in f['ORDERS']:
  trials+=1
  x=f['analyze'](a,order)
  if x:
   cells.setdefault(a,[]).append(x)
assert trials==14535 and sum(map(len,cells.values()))==83 and len(cells)==34
assert max(map(sum,cells))==18
zmax={a:max(cell[1][1] for cell in rows) for a,rows in cells.items()}
assert [a for a in zmax if zmax[a]>=Q(13,3)]==[(2,4,2)]
assert max(zmax.values())==5
print(trials,"exact schedule checks; 83 cells; 34 profiles; only (2,4,2) reaches 13/3")
