"""Independently count denominator triples and certify the small-prime lifts of higher-rank rows."""
from collections import Counter
from itertools import combinations_with_replacement,product
from math import prod,gcd
from fractions import Fraction
from sympy import primerange
def triples(m):
    units=[i for i in range(1,m) if gcd(i*(i+1),m)==1];inv={i:pow(i,-1,m) for i in range(1,m) if gcd(i,m)==1}
    return sum((x+1)*(y+1)*(inv[x*y%m]+1)%m==1 for x in units for y in units)
def f(x,c):return ((x+1)**2-c*x)**2-4*x*(x+1)**2
def genus(p,c):
    return 2+sum(1 if f(x,c)%p==0 else (2 if pow(f(x,c)%p,(p-1)//2,p)==1 else 0) for x in range(p))
def both(X,m):
    return prod(X)%m==prod(x+1 for x in X)%m==1
def smooth(k,p):
    return next((x for x in combinations_with_replacement(range(1,p-1),k) if len(set(x))>1 and both(x,p)),None)
def main():
    for p in [3,5,7,11,13,17,19,23,29,31,37,41,43]:
        if p>=11:
            m=triples(p);assert m==genus(p,1)-6
            for e in ([2,3] if p in [11,13] else [2]):
                got=triples(p**e);assert got==m*p**(e-1);print('rank3',p,e,got)
        else:
            print('rank3 exceptional',p,[triples(p**e) for e in (1,2,3)])
    for p in [5,7,11]:
        for k in range(4,10):
            w=smooth(k,p);assert bool(w) or (p,k)==(5,4)
            if w:
                deriv=[(pow(x,-1,p),pow(x+1,-1,p)) for x in w]
                assert any((a*d-b*c)%p for a,b in deriv for c,d in deriv);print('smooth',p,k,w)
    print('rank4 mod25',[(r,[t for t in range(5) if (r**4+5*r**3*t)%25==1 and ((r+1)**4+5*(r+1)**3*t)%25==1]) for r in [1,2,3]])
    assert all(not any((r**4+5*r**3*t)%25==1 and ((r+1)**4+5*(r+1)**3*t)%25==1 for t in range(5)) for r in [1,2,3])
    for p in primerange(13,200):
        for c in range(1,p):
            if c==p-1 or c==8:continue
            assert genus(p,c)>6
    x=[Fraction(1),Fraction(-2),Fraction(-1,2)]*2;assert prod(x)==prod(t+1 for t in x)==1
    print('global six',x)
if __name__=='__main__':main()
