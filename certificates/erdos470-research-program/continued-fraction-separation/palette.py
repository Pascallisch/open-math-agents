from math import prod,isqrt
P=[q for q in range(11,7000) if q%3==2 and q!=41 and all(q%d for d in range(2,isqrt(q)+1))]
Z=10**227
def I(qs):
    return (4*prod(q*q+q+1 for q in qs),7*prod(q*q for q in qs))
def away(n,d):return n*Z<=d*(Z-1)
a,b=I([q for q in P if q!=11][:201])
assert away(a,b)
a,b=I([q for q in P if q!=23][:200])
assert away(a,b) and away(a*(4702**2+4702+1),b*4702**2)
print('Omitting 11, at most 201 bases: below gap.')
print('Omitting 23, at most 200 bases, or at most 201 with largest >=4702: below gap.')
