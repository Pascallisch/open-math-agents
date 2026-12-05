from itertools import product
from math import prod,gcd
from fractions import Fraction as F
d=sorted(prod(p**i for p,i in zip((3,5,7,89,97),es)) for es in product((0,1),repeat=5))
M=d[-1];s=sum(d[:-1]);g=gcd(2*M,s+M);F0=92
mask=1
for z in d[:-1]:mask|=mask<<z
missing=((1<<(s+1))-1)^mask
coords=[]
while missing:
    q=missing&-missing
    coords.append(q.bit_length()-1)
    missing^=q
assert coords[:8]==[2,14,17,70,73,85,88,91]
assert coords[8:]==sorted(s-t for t in coords[:8])
assert min(y-x for x,y in zip(coords,coords[1:]))>=3
W=s-2*F0+1
C=2*F0-1
K=F(g*(M-g-C),2*M)
assert 104<K<105 and 3*W>=2*M and g>F0
assert K==F(906072,8633)
print(M,s,g,F0,W,"16 isolated holes")
print("reciprocal cap",K,"spacing ratio",K/(K-1))
