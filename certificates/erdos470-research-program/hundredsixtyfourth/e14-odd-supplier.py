"""Reproducible local lower cutoff, not a census of excess-14 numbers."""
from fractions import Fraction
from math import isqrt, prod
def prime(n):
    return n>=2 and all(n%k for k in range(2,isqrt(n)+1))
def support(m):
    out=set()
    for d in range(2,isqrt(m)+1):
        if m%d==0:
            out.add(d)
            while m%d==0:m//=d
    if m>1:out.add(m)
    return out
def chi21(r):
    assert r%2 and r%3 and r%7
    return (1 if r%3==1 else -1)*(1 if r%7 in (1,2,4) else -1)
classes=[q for q in range(139,1176,168) if ((q+1)//28)%7 in (3,5,6)]
assert classes==[139,475,1147]
passed=[]
for q in range(139,7028,168):
    if q%1176 not in classes or not prime(q):continue
    m=(q+1)//28
    assert m%2 and m%3 and m%7
    F=support(m)
    if F.intersection({5,89,97}) or not all(chi21(r)==1 for r in F):continue
    passed.append((q,m,sorted(F)))
assert passed==[(7027,251,[251])]
cap=prod(Fraction(p,p-1) for p in (5,7,89,97))*Fraction(7027,7026)
assert cap<Fraction(3,2)
print('CRT classes:',classes)
print('first complete local control:',passed[0])
print('core with just that supplier or a larger one always stays below 3/2:',cap)
