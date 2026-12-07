"""Nonsingular unit residues for two-singleton equation and excess 942."""
import json
from math import prod
from pathlib import Path
from sympy import primerange
j=json.loads(Path(__file__).with_name('singleton-product-parameters.json').read_text())
z=2**607-1; v=317**4*631*22171*z; t0=157*105*v*178**2-1
w=prod(s for s,_ in j['compatible_small_squares']); g=v*(t0*w)**2
b=104*sum(317**i for i in range(5))*632*22172*(z+1)*(t0*t0+t0+1)*prod(s*s+s+1 for s,_ in j['compatible_small_squares']); c=105*g
witnesses=[]
for ell in list(primerange(2,200))+[599]:
 result=None
 for p in range(1,ell):
  d=(b*(p+1)-c*p)%ell
  n=(157-b*(p+1))%ell
  if d and n:
   q=n*pow(int(d),-1,int(ell))%ell
   if q: result=(p,q); break
  if not d and not n:
   for q in range(1,ell):
    if (b*(q+1)-c*q)%ell: result=(p,q); break
  if result: break
 assert result
 witnesses.append((int(ell),*result))
print('Smooth unit witnesses:',witnesses)
assert c%8==3 and b%8==0 and (-157*pow(c,-1,8))%8==1
base=[d for d in range(1,316) if 315%d==0]
assert sum(base)==624 and sum(d for d in base if d!=315)==309
possible={0}
for d in base+[317,631]:
 possible |= {n+d for n in tuple(possible) if n+d<=942}
assert 942 not in possible
print('E=942 subset-sum excluded; base sum 624, base excluding 315 sum 309')
