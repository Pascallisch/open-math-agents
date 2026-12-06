"""Exact finite certificates used by the R259 polynomial output sieve."""
from math import factorial
from sympy import Poly, gcd, symbols

t=symbols('t')
polys={
 'P':Poly.from_list([125,1350,6360,17007,27890,28110,16180,4075],t),
 'Q':Poly.from_list([625,9000,57975,219765,540351,893175,992130,714015,302175,56125],t),
 'A':Poly.from_list([125,1350,6235,16107,25270,24135,12955,3025],t),
 'B':Poly.from_list([125,1350,6235,16107,25270,24135,12955,2900],t),
}
assert polys['A']-125==polys['B']

def modpoly(name,prime):
    P=Poly(polys[name].as_expr(),t,modulus=prime)
    assert P.degree()==polys[name].degree() and gcd(P,P.diff()).degree()==0
    return P

def ppow(V,p,P):
    U=Poly(1,t,modulus=P.get_modulus())
    while p:
        if p%2: U=(U*V).rem(P)
        p//=2
        V=(V*V).rem(P)
    return U

for name,r,idx in [('P',7,1),('Q',17,3),('A',13,1),('B',13,1)]:
    P=modpoly(name,r)
    T=Poly(t,t,modulus=r)
    X=T
    for j in range(1,P.degree()+1):
        X=ppow(X,r,P)
        if j==idx:
            assert gcd(X-T,P).degree()==0
    assert X==T
    print(name,'irreducible modulo',r)
for name,expected in [('A',[1,3,3]),('B',[3,4])]:
    P=modpoly(name,7)
    a,f=P.factor_list()
    assert all(k==1 and R.is_irreducible for R,k in f)
    assert a*__import__('functools').reduce(lambda v,w:v*w,(R for R,k in f))==P
    assert sorted(R.degree() for R,k in f)==expected
    print(name,'squarefree mod 7:',[(str(R.as_expr()),k) for R,k in f])
for i,name in enumerate('PQA'):
    for other in 'PQA'[i+1:]:
        assert gcd(polys[name],polys[other]).degree()==0
assert factorial(6)==720
derangements=[1]
for j in range(1,8): derangements.append(j*derangements[-1]+(-1)**j)
assert derangements[7]==1854
print('S7 seven-cycles 720; derangements 1854; P,Q,A are pairwise coprime.')
D=int(polys['B'].discriminant())
assert D==1391467626943695545196533203125
def valuation(n,r):
    a=0
    while n%r==0:
        n//=r
        a+=1
    return a
assert (valuation(D,3),valuation(D,5))==(3,23)
print('B discriminant has odd valuations at 3 and 5.')
