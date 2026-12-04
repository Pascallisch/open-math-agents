"""Independent septic 2-descent over finite integer rings, no number-field package."""
from itertools import product
from fractions import Fraction
from math import prod
from sympy import Matrix,Poly,Symbol, discriminant,gcd
x=Symbol('x')
def rn(m,cs=()):
    return tuple(cs)+(0,)*(m-len(cs))
def make_mul(F):
    n=len(F)-1
    def mul(a,b):
        w=[0]*(2*n-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b):w[i+j]+=u*v
        for k in range(2*n-2,n-1,-1):
            for j in range(n):w[k-n+j]-=w[k]*F[j]
        return tuple(w[:n])
    return mul
def matrix(a,mul):
    return Matrix.hstack(*(Matrix(mul(a,tuple(int(i==j) for i in range(len(a))))) for j in range(len(a))))
def plist(gs,one,mul):
    out=[one]
    for h in gs:out.extend([mul(z,h) for z in out])
    return out

f=(1,-1,1,1,1,1,1,1);mul=make_mul(f);one=rn(7,(1,))
F=Poly(sum(c*x**i for i,c in enumerate(f)),x)
assert F.count_roots()==1 and discriminant(F)==-(2**6)*29023
import sympy as sy
assert sy.isprime(29023)
assert F.eval(1)%4==2 and Poly(F.as_expr().subs(x,x+1).expand(),x,modulus=2)==Poly(x**7,x,modulus=2)
assert 16**3*5040*1364 < 18*sy.Rational(314,100)**3*4**3*7**7
for p in (3,5,7,11,13,17):
    assert [a for a in range(p) if F.eval(a)%p==0]==([1] if p==3 else [])
assert gcd(Poly(x**9-x,x,modulus=3),Poly(F.as_expr(),x,modulus=3)).degree()==1
principal3=(-1,0,1,0,1,1,1)
assert matrix(principal3,mul).det()==3
G=[rn(7,(-1,)),(1,-1,-1,-1,-1,-1,-1),(-1,-1,-1,-1,-1,0,0),(-1,-1,0,-1,-1,-1,0)]
pi=rn(7,(1,1))
H=[rn(7,(-50,-2)),rn(7,(-29,-2)),rn(7,(-2,-2,1))]
D=matrix(pi,mul).inv()
sq={tuple(i%8 for i in mul(w,w)) for w in product(range(4),repeat=7)}
def islocal(z):
    u=Matrix(z);v=0
    while all(t.q==1 for t in D*u):u=D*u;v+=1
    return v%2==0 and tuple(int(t)%8 for t in u) in sq
norms=[int(matrix(z,mul).det()) for z in G]
assert all(abs(q)==1 for q in norms)
dyad=plist(H,one,mul)
assert [i for i,u in enumerate(dyad) if islocal(u)]==[0]
# For local H generators test the square ordinates, for the quadratic generator in its ramified ring.
def rs2(q):
    q=Fraction(q);a,b=q.as_integer_ratio()
    v=(abs(a)&-abs(a)).bit_length()-1;w=(b&-b).bit_length()-1
    return (v-w)%2==0 and ((a>>v)-(b>>w))%8==0
for a in [-25,Fraction(-29,2)]:assert rs2(2*sum(c*a**i for i,c in enumerate(f)))
quad=make_mul((-2,-2,1)); xi=matrix((0,1),quad).inv(); u=Matrix([758,1030]);v=0
while all(t.q==1 for t in xi*u):u=xi*u;v+=1
assert v%2==0
ur=tuple(int(z)%8 for z in u)
w=next(w for w in product(range(4),repeat=2) if tuple(t%8 for t in quad(w,w))==ur)
out=[]; units_local_sq=[]
for mask,a in enumerate(plist(G,one,mul)):
    if islocal(a):units_local_sq.append(mask)
    if prod(n for i,n in enumerate(norms) if mask>>i&1)!=1:continue
    b=[j for j,h in enumerate(dyad) if islocal(mul(a,h))]
    print("unit mask",mask,"dyadic matches",b)
    if b:out.append(mask)
assert out==[0,13] and units_local_sq==[0]
print("field discriminant",discriminant(F),"septic units signed norms",norms,"Minkowski below 18")
print("squares mod 8",len(sq),"ramified quadratic valuation",v,"normalized unit mod8",ur,"sqrt mod8",w)
print("dyadic survivors",out,"unit products locally square",units_local_sq)
