"""Finite arithmetic in the 43 obstruction and the 283 arbitrary-modulus construction."""
from itertools import product
from math import prod, gcd
from sympy import Poly, symbols, discriminant, factorint, primerange

x,y = symbols('x y')
def f(x):
    return x*x+x+1

states = {(q*q%16,f(q)%8) for q in range(1,16,2)}
assert (1,1) in states and all((a*c%16,b*d%8) in states for (a,b),(c,d) in product(states,repeat=2))
print('all square block states',sorted(states))
for p in [43,283]:
    print('possible excess mod 32 at singleton',p,sorted({((p+1)*v-2*p*u)%32 for u,v in states}))

G=142*f(x)*f(y)-283*x*x*y*y-3
A,B,C=Poly(G,y).all_coeffs()
D=Poly(B**2-4*A*C,x)
print('quartic',D.as_expr())
bad=factorint(abs(int(D.LC()*discriminant(D.as_expr(),x))))
print('bad primes',bad)
cards={3:(2,2),5:(1,2,3),7:(1,1,1,3),11:(1,9),13:(1,11),17:(2,9),
       19:(1,15),23:(2,18),29:(5,8),31:(1,19),37:(2,8),
       47:(1,22),71:(1,43),173:(3,168),353:(6,323),5591:(4,756),174649:(2,165501)}
assert (set(bad)|set(primerange(2,41)))-{2}==set(cards)
for l,xs in sorted(cards.items()):
    a=142*prod(f(u) for u in xs[:-1])
    b=283*prod(u*u for u in xs[:-1])
    u=xs[-1]
    residual=a*f(u)-b*u*u-3
    derivative=a*(2*u+1)-2*b*u
    assert all(u%l for u in xs) and residual%l==0 and gcd(derivative,l)==1
    print(l,xs,'derivative',derivative%l)
n,d=284,283
eligible=0
for q in primerange(7,12000):
    if q%3!=2 or q==71 or f(q)%283==0:
        continue
    n*=f(q)
    d*=q*q
    eligible+=1
    if n>2*d:
        assert (eligible,q)==(646,10607)
        print('first index above two',eligible,q)
        break
else:
    raise AssertionError('missing bound')
