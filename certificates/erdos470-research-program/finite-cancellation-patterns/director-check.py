"""Small exact controls on the arbitrary-cluster identities and Pell-index proof."""
from fractions import Fraction
from math import comb, prod
from sympy import Poly, QQ, invert, symbols
x=symbols('x')
for W,es in [([0,2,6],[2,2,2]),([0,6],[4,4]),([0,2,4,6],[1,2,1,2]),([0,4],[3,5]),([0,4,6],[1,1,1])]:
    f=Poly(prod((x+d)**e for d,e in zip(W,es)),x,domain=QQ)
    g=Poly(prod(sum((x+d)**k for k in range(e+1)) for d,e in zip(W,es)),x,domain=QQ)
    M=abs(f.resultant(g)); K=sum(es)
    B=(M*invert(f,g)).set_domain('ZZ')
    H=(f*B-M).exquo(g)
    assert M%2==1 and M<=(W[-1]+1)**(K*K-sum(e*e for e in es))
    assert max(map(abs,B.all_coeffs()))<=(W[-1]+2)**(K*(2*K-1))
    for u in range(3,30,2):
        assert (2*M+4*B.eval(u))%4==2
    if len(W)==3 and es==[2,2,2]:assert B.eval(1)%2==0
    if W==[0,6] and es==[4,4]:assert B.eval(1)%2==1

def pell(j,n):
    # Multiply successively by 5+2√6 on the (√3,√2) coordinates.
    s,y=1,1
    for unused in range((j-1)//2):
        s,y=(5*s+4*y)%n,(6*s+5*y)%n
    return s,y
edges=((3,11,7),(5,109,7),(11,23,7),(13,1117,7),(17,373,7),(23,47,61),(47,1223,19))
for j,r,ell in edges:
    s,y=pell(j,r*r);assert y%r==0 and y%(r*r)
    assert (r*r+r+1)%ell==0
possible=[]
for j in range(1,33,2):
    s,y=pell(j,35)
    if (3*s-4)%7 and (3*s-2)%5: possible.append(j%16)
assert set(possible)=={1,15}
assert all((3*s*s-2*s-2)%7 for j in (1,15,17,31) for s,_ in [pell(j,7)])
for ell in (19,61):
    assert all((3*s*s-2*s-2)%ell for s in range(ell) if any((3*s*s-2*y*y-1)%ell==0 for y in range(ell)))
print('Cluster Bézout and parity controls pass on five patterns.')
print('Seven Pell index implications and residue exclusions at 5,7,19,61 pass.')
