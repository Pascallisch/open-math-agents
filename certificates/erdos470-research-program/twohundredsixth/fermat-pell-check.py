"""Exact continued fractions for the ramified squareclasses."""
from itertools import combinations
from math import isqrt,prod
from hashlib import sha256

F=(5,17,257,65537)
assert all(all(p%d for d in range(2,isqrt(p)+1)) for p in F)
def cf_period(D):
    a0=isqrt(D)
    assert a0*a0<D
    m,u,a=0,1,a0
    period=[]
    while True:
        m=u*a-m
        assert (D-m*m)%u==0
        u=(D-m*m)//u
        a=(a0+m)//u
        period.append(a)
        if u==1 and a==2*a0:return a0,period

def convergent(terms):
    x0,x=0,1;y0,y=1,0
    for a in terms:x0,x=x,a*x+x0;y0,y=y,a*y+y0
    return x,y

result={}
for j in (2,4):
    for support in combinations(F,j):
        D=2*prod(support)
        a0,per=cf_period(D)
        if len(per)%2==0:
            result[support]=False
            print(D,'period',len(per),'no negative Pell solution')
            continue
        x,y=convergent([a0,*per[:-1]])
        assert x*x+1==D*y*y
        z=y
        for r in F:
            while z%r==0:z//=r
        result[support]=z==1
        print(D,'period',len(per),'fundamental y bits',y.bit_length(),'outside support',z>1,
              'y fingerprint',sha256(y.to_bytes((y.bit_length()+7)//8,'big')).hexdigest())
        if z==1:assert (D,x,y)==(170,13,1)
assert [p for p,z in result.items() if z]==[(5,17)]

# Exhaustive small controls for two Pell sequences used without CF tables.
x0,y0=1,0
for n in range(1,120):
    x0,y0=x0+2*y0,x0+y0
    assert (y0%5==0)==(n%3==0)
    if n%2:
        assert all(y0%r for r in F[1:])
print('Pell divisibility controls match; proof does not depend on this finite test')

# D=170 with an unramified even exponent in the original factorization.
for r, order, factors in ((257,129,(3,43)),(65537,2979,(3,331))):
    D=170
    assert pow(D,(r-1)//2,r)==r-1
    def mul(x,y):
        a,b=x;c,d=y
        return ((a*c+D*b*d)%r,(a*d+b*c)%r)
    def power(x,k):
        z=(1,0)
        while k:
            if k&1:z=mul(z,x)
            x=mul(x,x);k>>=1
        return z
    ratio=tuple(-z%r for z in mul((13,1),(13,1)))
    assert power(ratio,order)==(1,0)
    assert all(power(ratio,order//f)!=(1,0) for f in factors)
    print('D=170 unramified r',r,'ratio',ratio,'exact order',order)
assert 3*13**2+170==677 and all(677%p for p in F)
