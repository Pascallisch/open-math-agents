"""Reproduce first compatible signed deficiency and verify the bundle/size arithmetic."""
from fractions import Fraction as F
from functools import reduce
from math import prod
from pathlib import Path
import runpy

M=runpy.run_path(str(Path(__file__).resolve().with_name('signed-catalogue.py')))
compatible=M['compatible']
data=M['data']
H=data['remaining_deficient_masks']
gamma=F(499,500)
bounds={}
for five, up in [(True,11),(False,1483)]:
    masks=[m for m in H if bool(m&2)==five]
    hits=[]
    for d in range(1,up+1):
        if d%6 not in (1,5):continue
        r=compatible(-d,masks)
        if r:hits.append((d,r))
    assert len(hits)==1 and hits[0][0]==up
    if five:assert len(hits[0][1])==15
    else:assert hits[0][1]==[69373]
    bounds[five]=hits[0][0]
    print('with5' if five else 'without5','catalogue masks',len(masks),
          'normalized first possible negative shift',-up,'surviving masks',len(hits[0][1]), flush=True)

C2=3*bounds[True]
C3=3*bounds[False]
m2=31
m3=3819
assert F(C2,m2)>1/gamma and (C2-2/gamma)/(m2-1)>1/gamma
assert 2+(C3-2)/(m3-1)>3/gamma
assert (C3-3/gamma)/(m3-1)>1/gamma
X=2/gamma
z=(C3-2*X)/(m3-2)
assert z>1/gamma and 3*z>3/gamma
c=(C3-X)/(m3-1)
v=2*c+c*c/X
assert v>3/gamma
print('last certified pair/triple suffix lengths',m2,m3,'triple worst comparison',v)
V=prod((6143,6911,8191,8747,13121,15551,23327))
K5=55335*V
K_no5=3*(1<<983)
assert F(2*C3*499,4500)-2>984+F(2,3) and F(3,2)**3<4
# Compare via integers, no floating logs or giant decimal strings.
for name,K,j,m,digits in [('with5',K5,2,m2+1,1076),
                          ('without5',K_no5,3,m3+1,1130600)]:
    assert K**(m+1)*499**m > 10**digits*(500*j)**m
    print(name,'N > 10**'+str(digits))
