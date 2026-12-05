from sympy import isprime, legendre_symbol
from sympy.ntheory.modular import crt
from math import gcd
x,S=43,1893
A,B=64*S-77*x*x,1-64*S
mods=[81,5,7,11,512,631,43,31,47,467]
vals=[B*pow(A,-1,81)%81,1,B*pow(A,-1,7)%7,B*pow(A,-1,11)%11,123*pow(x*x,-1,512)%512,-pow(77*x*x,-1,631)%631,1,1,1,1]
assert all(legendre_symbol(77,p)==-1 for p in (31,47,467))
z,m=map(int,crt(mods,vals))
assert gcd(z,m)==1
for k in range(10000):
 r=z+k*m
 if isprime(r): break
else: raise ValueError('no prime within bounded control search')
t=r*x*x
sig=(r+1)*S
assert (64*sig-77*t-1)%(512*81*5*7*11*631)==0
assert all((r+1)%p for p in (31,47,467))
assert t%512==123 and gcd(t,sig)==1 and gcd(t,1155)==1
assert (77*t+1)%3==0 and (77*t+1)%9!=0 and sig%3==0 and sig%9!=0
assert legendre_symbol((-77*r)%631,631)==1
print('r =',r,'CRT period =',m)
print('v3 both 1, x = 43, excluded from r+1:',(31,47,467))
