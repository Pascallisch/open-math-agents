"""Exact positive-index exclusions and the angular residue counts at 13 and 31."""
from fractions import Fraction as F
from itertools import product
from math import gcd

index=lambda p: F(p*p+p+1,p*p)
I225=index(3)*index(5)
assert I225*index(7)==F(7657,3675)>2
assert I225*index(13)*index(31)==F(20191,10075)>2
assert I225*index(11)*index(13)>2 and I225*index(11)*index(31)>2

def roots(t,r):
    target=(t+2)*(7-2*t)%r
    return {a for a in range(r) if (6*(a+t)**2-target)%r==0}

roots13={t:roots(t,13) for t in range(13)}
roots31={t:roots(t,31) for t in range(31)}
assert sum(map(len,roots13.values()))==12 and sum(map(len,roots31.values()))==30
counts={(i,j):0 for i,j in product((False,True),repeat=2)}
both=union=0
for t in range(403):
    a13=roots13[t%13]
    a31=roots31[t%31]
    counts[bool(a13),bool(a31)]+=1
    for a in range(403):
        s13,s31=a%13 in a13,a%31 in a31
        both+=s13 and s31
        union+=s13 or s31
assert counts=={(False,False):90,(True,False):105,(False,True):96,(True,True):112}
assert (both,union,403**2-union)==(360,16242,146167)
q=1_000_000_007
t=q*1561
assert (t%13,t%31)==(6,5) and not roots(t,13) and not roots(t,31)
t=q*6961
assert (t%403,(-t)%403)==(205,198)
assert 198%13 in roots(t,13) and 198%31 in roots(t,31)
assert t%2700==527 and 9*403*6961+30*403<q
print("index 225·7² and 225·13²·31²",I225*index(7),I225*index(13)*index(31))
print("nonresidue offsets mod 13 and 31", [t for t,a in roots13.items() if not a],[t for t,a in roots31.items() if not a])
print("t mod 403: neither, only 13, only 31, both",90,105,96,112)
print("pairs: union, both, excluded",union,both,403**2-union)
print("fixed q, h=1561: both impossible; h=6961: (t,a)=(205,198) mod 403 meets both")
