"""Independent explicit rectangle replay, without the recursive certificate."""
from fractions import Fraction as Rat
from math import prod,isqrt

P=(5,7,89,97)
def index(p,e):
    return Rat(p,p-1) if e is None else sum((Rat(1,p**j) for j in range(e+1)),Rat())
def prime(n):
    for k in range(2,isqrt(n)+1):
        if n%k==0:return False
    return n>1
def I(r,axes,levels):
    return Rat(r+1,r)*prod(index(p,e) for p,e in zip(axes,levels))
def E(r,axes,levels):
    return r*prod(p**e for p,e in zip(axes,levels))*(2*I(r,axes,levels)-3)

L=(2,4,2,4); limit=Rat(3,2); caps={73:2,103:2,127:2,151:4,157:None,163:None}
M=I(1,(*P,811),(None,)*5)/2
rmax=M/(limit-M)
rs=[r for r in range(17,190) if r<rmax and prime(r) and r not in P and r%3==1
    and all((r+1)%p for p in P) and I(r,P,L)<limit]
assert rs==list(caps)
peaks={}
possible=set()
for r,b in caps.items():
    if b is not None:assert I(r,P,(b+2,*L[1:]))>limit
    hi=I(r,P,(b,None,None,None)); assert hi<limit
    upper=3/(3-2*hi)
    peaks[r]=str(upper)
    possible.update((r,q) for q in range(811,int(upper)+1,840) if q<upper and prime(q))

rows={(73,811):(2,4),(151,811):(4,4),(151,3331):(4,4),
      (157,811):(4,4),(157,3331):(6,4),(157,5011):(6,6),
      (157,5851):(8,6),(163,811):(4,4)}
assert set(rows)==possible
for (r,q),(b,c) in rows.items():
    axes=(*P,q)
    if b>2:assert I(r,axes,(b-2,None,None,None,None))<limit
    if c>4:assert I(r,axes,(None,c-2,None,None,None))<limit
    assert E(r,axes,(b,c,2,4,3))>7
    print(r,q,b,c,'corner excess',E(r,axes,(b,c,2,4,3)))
print('Explicit rectangle replay confirms all 8 pairs; no height cutoffs.')

# Independent extension when the second odd exponent is at least 3.
rep_rs=[r for r in range(17,191) if r-1<rmax and prime(r) and r not in P and r%3==1
        and all((r+1)%p for p in P) and I(r,P,L)<limit]
assert rep_rs==list(caps)
rpairs=set()
for r,b in caps.items():
    axes=(*P,r)
    if b is not None:
        assert prod(index(p,e) for p,e in zip(axes,(b+2,4,2,4,3)))>limit
    hi=prod(index(p,e) for p,e in zip(axes,(b,None,None,None,None)))
    assert hi<limit
    upper=3/(3-2*hi)
    rpairs.update((r,q) for q in range(811,int(upper)+1,840) if q<upper and prime(q))
repeated_rows={(73,811):(2,4),(151,811):(4,4),(151,3331):(4,4),
    (157,811):(4,4),(157,3331):(6,4),(157,5011):(6,4),
    (157,5851):(6,6),(157,6691):(6,6),(163,811):(4,4)}
mixed=(151,5011)
assert rpairs==set(repeated_rows)|{mixed}
def RR(r,q,levels):
    return prod(index(p,e) for p,e in zip((*P,r,q),levels))
def lower_excess(r,q,b,c):
    levels=(b,c,2,4,3,3)
    n=prod(p**e for p,e in zip((*P,r,q),levels))
    return n*(2*RR(r,q,levels)-3)
for (r,q),(b,c) in repeated_rows.items():
    if b>2: assert RR(r,q,(b-2,None,None,None,None,None))<limit
    if c>4: assert RR(r,q,(None,c-2,None,None,None,None))<limit
    assert lower_excess(r,q,b,c)>7
    print('repeated',r,q,b,c,'corner excess',lower_excess(r,q,b,c))
r,q=mixed
assert RR(r,q,(2,None,None,None,None,None))<limit
assert RR(r,q,(4,4,None,None,None,None))<limit
assert lower_excess(r,q,6,4)>7 and lower_excess(r,q,4,6)>7
print('repeated mixed row',r,q,'both low strips and both high corners checked.')
print('Explicit rectangle replay confirms all 10 repeated-partner pairs; no height cutoffs.')
