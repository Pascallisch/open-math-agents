"""Construct positive prime/exponent conditions for both eligibility implementations."""
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from small_parameter import P,prime_phase
from small_parameter_orbit import addprime
total=0
for p in P[:80]:
    div=(p+1)//2
    if div%25==0:continue
    if div%5==0:div//=5
    for a in range(1,41):
        x=25**a
        if (5*x-1)%p==0:continue
        t0=25*pow(5*x-1,-1,p)%p
        v=5*pow(x,-1,div)%div
        t=t0+p*((v-t0)*pow(p,-1,div)%div)
        assert ((5*x-1)*t-25)%p==0 and (x*t-5)%((p+1)//2)==0
        first=prime_phase(t,p);second=addprime((1,1),t,p)
        assert first and second
        assert (a-first[0])%first[1]==0 and (a-second[0])%second[1]==0
        assert first[1]==second[1] and (second[0]-first[0])%first[1]==0
        total+=1
print('constructed positive prime/exponent instances',total)
