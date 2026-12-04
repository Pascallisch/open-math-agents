"""Director check by interpolation on the curve, independently of Jacobian addition."""
from itertools import product
from sympy import Poly, QQ, Rational, Symbol, expand, invert, Matrix
z=Symbol("z")
x=z-2
g=expand(x**5+2*x**4+4*x**3+8*x**2-16*x+32)
# Local branch of y=sqrt(g(z)) through P=(x,y)=(-2,8).
Y=[Rational(8)]
for j in range(1,7):
    Y.append((g.coeff(z,j)-sum(Y[i]*Y[j-i] for i in range(1,j)))/16)
# Determine the divisor of A(z)-B(z)y by forcing contact seven at P.
# A has degree four, B=z²+bz+c. Contact orders five and six determine b,c.
M=Matrix([[Y[4],Y[5]],[Y[5],Y[6]]])
b,c=M.inv()*Matrix([-Y[3],-Y[4]])
B=z*z+b*z+c
A=Poly(B*sum(v*z**j for j,v in enumerate(Y)),z).rem(Poly(z**5,z)).as_expr()
F,R=Poly(g*B**2-A**2,z,domain=QQ).div(Poly(z**7,z,domain=QQ))
assert not R and F.degree()==2 and F.LC()==1 and c
red=lambda v,n:int(v.p)*pow(int(v.q),-1,n)%n
s1,s2=-F.nth(1),F.nth(0)
assert [red(s1,9),red(s2,9)]==[6,3]
# y of 7D is -A/B at the residual two roots. Reduction is at +P;
# evaluate after exact polynomial inversion, which allows nonintegral bases.
v=Poly(-A,z,domain=QQ)*invert(Poly(B,z,domain=QQ),F)
v=v.rem(F)
assert red(v.nth(0),3)==2  # 8 mod 3
assert red(v.nth(1),3)==red(Y[1],3)  # derivative of y at P
# Linear parts of the two regular one-forms integrated on Sym^2 in s1,s2.
# The Abel map is etale at 2P (P is not a Weierstrass point).
c0=1/(2*Y[0])
c1=-Y[1]/(2*Y[0]**2)
log0=c0*s1-c1*s2
log1=-2*log0-c0*s2
assert [red(log0/3,3),red(log1/3,3)]==[1,0]
print("Residual quadratic for z=x+2:",F.as_expr())
print("s1,s2 modulo 9:",red(s1,9),red(s2,9))
print("log(5D)/3 modulo 3:",red(log0/3,3),red(log1/3,3))
# Independently count points over F3 and F9=F3[i] with i²=-1.
def add(a,b):
    return ((a[0]+b[0])%3,(a[1]+b[1])%3)
def mul(a,b):
    return ((a[0]*b[0]-a[1]*b[1])%3,(a[0]*b[1]+a[1]*b[0])%3)
def rhs(t):
    v=(1,0)
    for k in (2,4,8,-16,32):
        v=add(mul(v,t),(k,0))
    return v
counts=[]
for field in ([(i,0) for i in range(3)],list(product(range(3),repeat=2))):
    counts.append(1+sum(mul(y,y)==rhs(t) for t in field for y in field))
print("C(F3), C(F9), J(F3):",*counts,(counts[0]**2+counts[1])//2-3)
assert counts==[3,7] and (counts[0]**2+counts[1])//2-3==5
