"""Exact formal checks, not a traversal of actual divisor-sum cores."""
from fractions import Fraction as Q
from math import gcd
import sympy as s

p,h,d,l,k,q,r,j,d1,d2 = s.symbols('p h d l k q r j d1 d2')
B = (d*p-h)*p**2*q**4/2
D = d**3+l*h
C = h**3+(3*d-k)*h**2+(4*d*d-l)*h+2*d**3-d*l
F = D*p-C
G = l*l+(d*k-3*d*d)*l+d**4
V = D*(d*l*p-d*h*h-l*h-d*(3*d*d-l)) - d**3*l*k + 2*d**6
assert s.expand(V-d*l*F+(d*d+h*h)*G) == 0
assert s.expand((d**3+l*h)*p-C) == s.expand(
    h*h*k-h**3-3*d*h*h-3*d*d*h+d*d*(d*p-h-2*d)+l*((p+1)*h+d))
assert s.expand(j*(r*r+r+1)-2*B+6*r) == s.expand(j+r*(6+j*(r+1))-2*B)
expr = (G.subs(k,2*d**3/l)-3*d**4/4) - (l-3*d*d/2)**2
assert s.expand(expr)==0
print("4 symbolic identities")

for m in range(1, 125):
    eta=Q(m,1000)
    u=-Q(1,2)+eta/2
    v=a=-Q(1,2)
    b=-Q(1,2)+eta
    herror=-1+eta
    werror=-1+eta
    e1=max(herror, 2*u, u+v, 2*v, a+werror, b+u, -1)
    e2=max(herror, 2*u, -3+5*eta/2)
    assert e1 <= -1+3*eta/2
    assert e2 <= -1+eta
    assert 2*eta + eta + max(u, v, a, b, e1, e2) <= -Q(1,2)+4*eta < 0
    assert 2*eta + max(e1+Q(1,2), eta+max(u,v,a,b,e1)) <= -Q(1,2)+4*eta < 0
print("124 exact interior exponent tests")

cells=tests=0
for m in range(1,90):
    for n in range(1,90):
        a = 3*m*n-m*m-n*n
        if a <= 0 or gcd(m,n) != 1:
            continue
        d,k,l,j = m**3*n, m*m*a, m**7*n, a*a
        assert l*l+(d*k-3*d*d)*l+d**4==0 and d*k*k==j*l
        rem=d**3*l*k-2*d**6
        assert 0<k<=d and 0<l<3*d*d and rem!=0
        # Such formal values really can pass both first integrality steps.
        # The third check rejects them whenever the modulus exceeds the remainder.
        cells+=1
        for h in (d, 5*d, abs(rem)//l+1, abs(rem)//l+2):
            D=d**3+l*h
            C=h**3+(3*d-k)*h*h+(4*d*d-l)*h+2*d**3-d*l
            assert (d*l*C-rem)%D==0
            if D>abs(rem):
                assert C%D!=0
                tests+=1
print(cells, "rational controls solving the first two integer equations;",tests,"third-divisibility rejections")

nchecks=0
for D in range(1,100,2):
    for K in range(1,(D+1)//2):
        assert (D-2*K)*(5*D-2*K)%8==5
        nchecks+=1
print(nchecks,"mod-eight variant controls")
