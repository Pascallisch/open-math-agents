"""Local unit-solubility and quartic replay for the fixed G prefix."""
import json
from math import prod
from pathlib import Path
from sympy import Poly, Symbol, gcd, primerange, discriminant

j=json.loads(Path(__file__).with_name('singleton-product-parameters.json').read_text())
z=2**607-1
v=317**4*631*22171*z
t=157*105*v*178**2-1
w=prod(s for s,_ in j['compatible_small_squares'])
g=v*(t*w)**2
b=104*sum(317**i for i in range(5))*632*22172*(z+1)*(t*t+t+1)*prod(s*s+s+1 for s,_ in j['compatible_small_squares'])
c=105*g
a=c-b
assert (a%599,(b-157)%599)==(0,292)

def f(p,q):
 return b*(p*p+p+1)*(q*q+q+1)-c*p*p*q*q-157

def derivatives(p,q):
 return (b*(2*p+1)*(q*q+q+1)-2*c*p*q*q,
         b*(2*q+1)*(p*p+p+1)-2*c*q*p*p)

witnesses=[]
for ell in primerange(3,200):
 witness=None
 for p in range(1,ell):
  for q in range(1,ell):
   if f(p,q)%ell==0 and any(d%ell for d in derivatives(p,q)):
    witness=(p,q); break
  if witness: break
 assert witness is not None
 witnesses.append((int(ell),*witness))
print('Odd primes below 200: smooth unit witnesses',len(witnesses))
print('Witnesses:',witnesses)
# Fix p=1. v2(df/dq)=1 at every odd q and f(1,1)=0 mod 8;
# generalized Hensel proves an odd q exists for every power of 2.
assert b%(2**615)==0 and c%2==1 and f(1,1)%8==0
assert derivatives(1,1)[1]%4==2
q=1
for k in range(3,1000):
 assert f(1,q)%(2**k)==0
 if f(1,q)%(2**(k+1)):
  q+=2**(k-1)
 assert f(1,q)%(2**(k+1))==0
print('Two-adic lift to 2^1000 checked; generalized Hensel gives all powers')
x=Symbol('x')
h=b*(x*x+x+1)
quartic=Poly(h*h+4*(c*x*x-h)*(h-157),x,modulus=5)
assert [int(k)%5 for k in quartic.all_coeffs()]==[2,4,3,1,4]
assert int(discriminant(quartic.as_expr(),x))%5==4
assert gcd(quartic,quartic.diff()).degree()==0
print('Discriminant quartic mod 5:',[int(k)%5 for k in quartic.all_coeffs()])
print('Quartic discriminant mod 5:',int(discriminant(quartic.as_expr(),x))%5)
print('Singleton obstruction A mod 599, (B-157) mod 599:',a%599,(b-157)%599)
