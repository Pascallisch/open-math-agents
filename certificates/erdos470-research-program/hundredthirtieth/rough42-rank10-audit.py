"""Director independent reconstruction of the rank-ten {1,2} filter."""
from fractions import Fraction as F
from itertools import islice,count
from math import prod,gcd,isqrt

def prime(p):
    return p>1 and all(p%i for i in range(2,isqrt(p)+1))
def selected(e,n,exclude=()):
    return tuple(islice((p for p in count(43,2) if p not in exclude and prime(p)
                         and gcd(sum(p**i for i in range(e+1)),105)==1),n))
def ratio(es):
    return prod(F(sum(p**i for i in range(e+1)),p**e) for p,e in es)
def maxratio(n1,n2,omit1=(),omit2=()):
    return ratio((*((p,1) for p in selected(1,n1,omit1)),
                  *((p,2) for p in selected(2,n2,omit2))))
I=F(15,13)
for i in (2,8,10):assert maxratio(i,10-i)<I
assert 61>42 and (47*47+47+1)%61==0
for a,b in [((61,),()),((),(47,))]:assert maxratio(6,4,a,b)<I
assert maxratio(4,6,(),(47,))<I
for q in (43,67,73):assert maxratio(4,6,(61,q),())<I
for q in (47,59,71):assert maxratio(4,6,(61,),(q,))<I
partial=ratio(((43,1),(67,1),(73,1),*((q,2) for q in (47,59,71,83,89,101))))
bound=partial/(I-partial)
assert 179<bound<180
cand=tuple(q for q in range(74,180) if prime(q) and gcd(q+1,105)==1)
assert cand==(103,127,151,157,163)
mandatory_sigma=44*68*74*(47**2+47+1)*(59**2+59+1)*(71**2+71+1)
for q,ell in zip(cand,(37,11,11,3541,17)):
    assert prime(ell) and gcd(ell,210)==1 and mandatory_sigma%ell==0
    assert pow(-105*43*67*73*q,(ell-1)//2,ell)==ell-1
print("Every nonzero even singleton count excluded. Verified forced r and inert output table:",cand)
