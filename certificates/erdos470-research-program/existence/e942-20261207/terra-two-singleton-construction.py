"""Exact divisor parametrization for two new singleton bases after G."""
import json
from math import gcd,prod
from pathlib import Path
from sympy import primerange
j=json.loads(Path(__file__).with_name('singleton-product-parameters.json').read_text())
z=2**607-1
v=317**4*631*22171*z
t=157*105*v*178**2-1
w=prod(p for p,_ in j['compatible_small_squares'])
g=v*(t*w)**2
b=104*sum(317**i for i in range(5))*632*22172*(z+1)*(t*t+t+1)*prod(p*p+p+1 for p,_ in j['compatible_small_squares'])
a=105*g-b
T=b*b+a*(b-157)
assert a>0 and b>157 and gcd(a,b)==1
assert T%a==b*b%a
assert (a%599,b%599,(b-157)%599)==(0,449,292)
assert (-(b-157)*pow(b,-1,599))%599==569
assert b//a==130111113649 and (2*b+a)//a==260222227300
assert all(T%int(p) for p in primerange(2,1000))
print('gcd(A,B):',gcd(a,b))
print('T digits:',len(str(T)))
print('T has no prime divisor below 1000')
print('s+t residue modulo 599:', (-(b-157)*pow(b,-1,599))%599)
print('smaller prime interval:',b//a+1,(2*b+a)//a)
print('No factorization, primality, or candidate is asserted.')
