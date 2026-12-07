"""Exact coefficient and modular controls for the terminal five-row argument."""
from fractions import Fraction as F
from math import gcd, prod


def multiply(p, q):
    out = [F(0)]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return out


def product(polys):
    total = [F(1)]
    for p in polys:
        total = multiply(total,p)
    return total


def variance_control(cs, omega, a, k):
    s = 2*a
    M = s*k+1
    alpha = [s/v for v in omega]
    V2 = sum(omega[i]*omega[j] for i in range(3) for j in range(i+1,3))
    C2 = sum(c*v*v for c,v in zip(cs,omega))
    C3 = sum(c*c*v**3 for c,v in zip(cs,omega))
    L3 = sum(cs[i]*omega[i]**2*omega[j]+cs[j]*omega[j]**2*omega[i]
             for i in range(3) for j in range(i+1,3))
    mu = (V2-M)/C2
    xs = [[c*mu, x] for c,x in zip(cs,alpha)]
    plain = product(xs)
    shifted = product([[y+1,x] for y,x in xs])
    difference = [x-y for x,y in zip(shifted,plain)]
    assert difference[-1] == 0
    actual = [x-y for x,y in zip(multiply([-M,s],difference[:-1]),plain)]
    predicted = prod(alpha)*(mu**2*C3-mu*L3+prod(omega)-M**2)/s**2
    assert actual[2:] == [0,0] and actual[1] == predicted
    return C3/C2**2-1, actual[1]


for cs, expected in (([1,2,1],F(1,8)), ([1,2,2],F(2,25)), ([1,1,1],F(0))):
    variance, linear = variance_control(cs,[F(1,3)]*3,1,100)
    assert variance == expected
    print("coefficients",cs,"limiting variance",variance,"linear term at k=100",linear)
    variance_control(cs,[F(1,3)+F(1,100),F(1,3)-F(1,100),F(1,3)],3,20)

# Formal dual residue control with nonzero bounded high residue u.
P, B, a, d, k = 101, 503, 1, 1, 2
M, Z = 2*a*k+1, B+k
assert d*Z == M*P
cs = (1,2,1)
u, b, ts = 1, 2, (22,9,20)
xs = tuple(t*P+c*u+c*b*B for t,c in zip(ts,cs))
assert all(gcd(x,P*B) == 1 and x%2 == 1 for x in xs)
h, v = pow(B,-1,P), pow(P,-1,B)
assert (h*B-u)%P == 0
for t,c,x in zip(ts,cs,xs):
    assert (v*x*P+h*c*B-c*u-t*P)%(P*B) == 0
offsets = [(x-c*xs[0])//P for c,x in zip(cs[1:],xs[1:])]
short = [t-c*ts[0] for t,c in zip(ts[1:],cs[1:])]
g = gcd(*offsets)
assert offsets[0]*short[1] == offsets[1]*short[0]
z = short[0]*g//offsets[0]
assert 0 < abs(z) and (v*P*g-z)%B == 0
mu = F(g*u-b*k,z)
for c,t,x in zip(cs,ts,xs):
    alpha = (F(g*t*d,M)+c*b)/z
    assert x == alpha*Z+c*mu
print("formal dual control reconstructed",xs,"with common intercept",mu)
