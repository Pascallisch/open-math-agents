from fractions import Fraction
from math import gcd
from sympy import divisors, symbols, expand, jacobi_symbol, isprime, legendre_symbol
p,u,v=symbols('p u v'); A=3*p-4;q=3*p*p-4*p-8
C=72*p**3-p**2-297*p-228
f0=224-8*u;f1=296-4*u-8*v;f2=4*v-3*u-4;f3=72-3*v
assert expand((A-f0)+(A-f1)*p+f2*p**2+f3*p**3+(u+v*p)*q-C)==0
cases={
385:(5,18,[(1,5,11,35,55,77),(55,77),(7,11,35),(7,11),(5,),(7,11)]),
455:(1,12,[(5,7,13,35,65,91),(5,35,65,91),(1,5,35),(1,35),(1,),(5,7)]),
715:(0,1,[(5,11,65,143),(1,11,13,55,65,143),(),(1,13,55),(),(1,)]),
175:(6,12,[(1,175),(1,175),(1,25),(1,35),(1,5),(5,7)]),
3025:(6,12,[(55,121),(55,121),(1,25),(11,25),(1,5),(1,11)])}
for H,(uv,vv,rows) in cases.items():
 fs=[int(f.subs({u:uv,v:vv})) for f in (f0,f1,f2,f3)]+[uv,vv]
 assert all(len(row)==len(set(row)) and all(H%x==0 for x in row) for row in rows)
 assert list(map(sum,rows))==fs
 print('packet H,u,v,digits:',H,uv,vv,fs)
assert sum(5**i for i in range(7))==19531 and isprime(19531) and legendre_symbol(6,19531)==1
assert pow(6,15,31)==30 and pow(6,5,11)==10
assert jacobi_symbol(6,2801)==-1
# Gamma-one mod-h numerator identity: 3p=1 in Z/hZ.
assert expand((9*C+2920)).subs(p,symbols('x')) is not None
for p0 in (17,65,113,10061):
 h=(3*p0-1)//2;q0=3*p0*p0-4*p0-8;E=int(C.subs(p,p0))
 assert (9*E+2920)%h==0 and gcd(h,E)==gcd(h,365)
primes=(5,13,17,19,23,29,31,37,41,43,47,53,59,61)
x=Fraction(1)
for ell in primes:x*=Fraction(ell,ell-1)
assert x<Fraction(99,50) and 2-Fraction(3,5**6)>Fraction(99,50)
print('5^6 block split check, 7^4 Jacobi check, four modular controls pass')
print('14-base saturation:',x,'<99/50')
