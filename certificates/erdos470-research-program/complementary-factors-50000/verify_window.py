"""Check the earlier 8,247 certificates and the uniform identity for the last Q."""
from fractions import Fraction
from math import gcd
from pathlib import Path
import runpy
from sys import argv

here=Path(__file__).resolve().parent
earlier=(Path(argv[1]) if len(argv)>1 else here)/'verify_complement_evidence.py'
old=runpy.run_path(str(earlier))
assert old['open_cases']=={49791} and len(old['inputs'])==8248

p,q,Q=593,2371,49791
assert q==4*p-1 and Q==3*7*q and old['factor'](p)==((p,1),)
sigma=old['sigma']
ratio=Fraction(2*(Q+1),sigma(Q))
assert ratio==Fraction(778,593) and (p+1)%3==0 and gcd(778,3)==1
# If p occurs to only the first power, p+1 divides sigma(h), whereas
# sigma(h)=778*(h/p) is coprime to 3. Thus p² divides h.
c=p**2
full_rows=3
layers={1:[1],p:[1,3,21],p*p:[7,q,3*q]}
for denom,ds in layers.items():
    assert c%denom==0 and len(set(ds))==len(ds) and all(Q%d==0 for d in ds)
# Uniform coefficient 3 on all other h-divisors. On each displayed
# denominator j, the h-divisor h/j gets exactly the specified Q factors.
achieved=full_rows*ratio+sum(Fraction(sum(ds)-full_rows,j) for j,ds in layers.items())
assert achieved==2
gap=2-1-3*(ratio-1)
assert gap==Fraction(38,p)
# Independently check the finite-core version of the proof: the cQ coins
# are represented as integers, with no duplicate entries or hidden reuse.
subset=[(c//j)*d for j,ds in layers.items() for d in ds]
assert len(set(subset))==len(subset) and all(c*Q%d==0 for d in subset)
outside_mass=c*ratio-sigma(c)
assert outside_mass>=0 and outside_mass.denominator==1
assert 3*outside_mass+sum(subset)==2*c
print('Q',Q,'index',ratio,'coverage of the excess divided by h',achieved)
print('complete covered complementary factors',len(old['inputs']),'remaining 0')
