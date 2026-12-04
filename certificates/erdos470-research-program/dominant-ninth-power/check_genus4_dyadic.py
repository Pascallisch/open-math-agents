"""Ninth-power descent using integer matrices, Minkowski and finite residue rings."""
from itertools import product
from math import factorial, lcm, prod
from fractions import Fraction
from sympy import Matrix, Poly, Symbol, discriminant, primerange, isprime, gcd

x=Symbol('x')
def mul_ring(f):
    n=len(f)-1
    def mul(a,b):
        w=[0]*(2*n-1)
        for i,ai in enumerate(a):
            for j,bj in enumerate(b):
                w[i+j]+=ai*bj
        for k in range(2*n-2,n-1,-1):
            c=w[k]
            for j,fj in enumerate(f[:-1]):
                w[k-n+j]-=c*fj
        return tuple(w[:n])
    return mul

def reg(a,mul):
    return Matrix([mul(a,tuple(int(i==j) for i in range(len(a)))) for j in range(len(a))]).T

def plist(gs,one,mul):
    Y=[one]
    for z in gs: Y += [mul(a,z) for a in Y]
    return Y

def rational_square(z):
    a,b=Fraction(z).as_integer_ratio()
    v,w=(abs(a)&-abs(a)).bit_length()-1,(b&-b).bit_length()-1
    return (v-w)%2==0 and ((a>>v)-(b>>w))%8==0

def ring_test(f,uniformizers):
    n=len(f)-1;mul=mul_ring(f)
    inv=[reg(u,mul).inv() for u in uniformizers]
    Ds=[]
    for a in inv:
        Q=lcm(*(int(v.q) for v in a))
        Ds.append((tuple(tuple(int(v*Q) for v in row) for row in a.tolist()), Q))
    squares={tuple(s%8 for s in mul(z,z)) for z in product(range(4),repeat=n)}
    def local(z):
        for matrix,Q in Ds:
            v=0
            while True:
                y=tuple(sum(a*b for a,b in zip(row,z)) for row in matrix)
                if any(c%Q for c in y):break
                z=tuple(c//Q for c in y);v+=1
            if v%2:return False
        return tuple(c%8 for c in z) in squares
    return local,len(squares)

f=(1,-1,1,1,1,1,1,1,1,1); F=Poly(sum(c*x**i for i,c in enumerate(f)),x)
assert Poly(F.as_expr(),x,modulus=3).is_irreducible
assert F.count_roots()==1 and discriminant(F)==2**8*283*3607 and isprime(283) and isprime(3607)
b=sum(x**i for i in range(5))
diff=Poly(((F.as_expr()-(x+1)*b**2)/2).expand(),x)
assert gcd(Poly(diff.as_expr(),x,modulus=2),Poly(b,x,modulus=2)).degree()==0
# Minkowski bound strictly <40 using Pi>3.14 and sqrt(2^8*283*3607)<16166.
assert 16166**2>discriminant(F)
assert Fraction(400,314)**4*factorial(9)*16166 < 40*9**9
relevant=[]
for p in primerange(2,40):
    _,fac=Poly(F.as_expr(),x,modulus=p).factor_list()
    for z,e in fac:
        if p**z.degree()<40:relevant.append((p,z.degree(),e))
assert sorted(relevant)==[(2,1,1),(2,4,2),(7,1,1),(17,1,1),(31,1,1)]
generators=[1-x-x**2-x**3-x**4-2*x**5-2*x**6-2*x**7-x**8,
            x**5+x**4+x**3+x**2+x,
            x**8+2*x**7+2*x**6+2*x**5+2*x**4+x**3+x**2+2*x,
            -x**8-x**7-x**6-x**5-x**4-x**3+1,
            x**7+x**6+x**5+x**4+x**3+x**2+2*x+1]
def tuple9(z):
    z=Poly(z,x);return tuple(int(z.nth(i)) for i in range(9))
mul=mul_ring(f); one=tuple9(1); principal=[tuple9(z) for z in generators]
assert [abs(reg(z,mul).det()) for z in principal]==[2,16,7,17,31]
assert Poly(generators[1],x,modulus=2).rem(Poly(b,x,modulus=2)).is_zero
assert int(Poly(generators[1],x).eval(1))%2==1
U=[tuple9(z) for z in [-1,x,-x**7-2*x**6-2*x**5-2*x**4-x**3-x**2-x-1,
                         -x**8-x**7-x**6+2,-x**5-x**4-x**3-x**2-1]]
norm=[reg(z,mul).det() for z in U+principal[1:2]]
assert norm==[-1,-1,-1,-1,-1,-16]
local,nsq=ring_test(f,principal[:2])
assert [i for i,z in enumerate(plist(U,one,mul)) if local(z)]==[0]
C=[tuple9(z) for z in [2*(-33-x),-29-2*x,x**4-x**3+x**2-x+1,x**2-2*x-2,-2*(x**3+x**2+3*x-3)]]
L=plist(C,one,mul)
assert [i for i,z in enumerate(L) if local(z)]==[0]
for r in [-33,Fraction(-29,2)]:
    assert rational_square(2*sum(v*r**i for i,v in enumerate(f)))
for g,pi in [((-2,-2,1),(0,1)),((-3,3,1,1),(1,1,0))]:
    n=len(g)-1;M=mul_ring(g);y=(0,1)+(0,)*(n-2);o=(1,)+(0,)*(n-1);q=o;val=[0]*n
    for c in f:
        val=[a+2*c*b for a,b in zip(val,q)];q=M(q,y)
    loc,_=ring_test(g,[pi]);assert loc(tuple(val));print('point ordinate squared',g,val)
G=plist(U+principal[1:2],one,mul)
out=[]
for i,z in enumerate(G):
    if i.bit_count()%2:continue
    matches=[j for j,w in enumerate(L) if local(mul(z,w))]
    out.extend((i,j) for j in matches)
assert out==[(0,0),(12,1),(33,5),(45,4)]
print('Minkowski <40, principal ideal norms 2,16,7,17,31; square residues modulo 8',nsq)
print('four global, local pairs',out)
