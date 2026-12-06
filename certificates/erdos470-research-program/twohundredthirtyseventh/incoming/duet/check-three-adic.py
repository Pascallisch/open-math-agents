"""Independent exact checks of Duet's valuation cases and the paired-order extension."""
from math import isqrt


def ptest(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def v3(n):
    j=0
    while n%3==0: n//=3;j+=1
    return j


n=0
for p in range(5,3000,2):
    if not ptest(p):continue
    geo=term=1
    for e in range(1,82):
        term*=p;geo+=term
        if e%2==0 or p%3==1:
            assert v3(geo)==(v3(e+1) if p%3==1 else 0)
            n+=1
assert n==25607
print(f'{n} independent exact valuation checks')


def factors(n):
    p=2;pr=[]
    while p*p<=n:
        if n%p==0:
            pr.append(p)
            while n%p==0:n//=p
        p=3 if p==2 else p+2
    if n>1:pr.append(n)
    return set(pr)


for q in (13,37,61,73,97,109):
    seen=factors((q+1)//2); assert seen and 3 not in seen
    for ell in seen:assert q%ell==ell-1
    for j in (1,2):
        r=3**(j-1);t=q**r
        A=t*t+t+1;B=t*t-t+1
        assert v3(A)==1 and v3(B)==0
        a=factors(A//3);b=factors(B)
        assert a and b and not (a&b) and not (seen&(a|b))
        for ell in a:assert pow(q,3*r,ell)==1 and pow(q,r,ell)!=1
        for ell in b:assert pow(q,3*r,ell)==ell-1 and pow(q,r,ell)!=ell-1
        seen|=a|b
    assert len(seen)>=5
print('Six finite q controls, two cyclotomic levels each, exact order and distinctness checked')

for p,r,s,k in [(344153,1549,49363,2),(1346129,47269,811,2)]:
    assert p*p+p+1==r**k*s and ptest(p) and ptest(r) and ptest(s)
print('Both corrected non-unit length-three output valuations checked')
