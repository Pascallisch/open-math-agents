"""All-height rank-10 {1,2}-exponent obstruction, V bases >42."""
from fractions import Fraction
from math import gcd,prod,isqrt
from sympy import primerange,kronecker_symbol
ps=[int(p) for p in primerange(43,1000)]
one=[p for p in ps if gcd(p+1,3*5*7)==1]
two=[p for p in ps if gcd(p*p+p+1,3*5*7)==1]
assert one[:10]==[43,61,67,73,103,127,151,157,163,193]
assert two[:10]==[47,59,71,83,89,101,113,131,167,173]
target=Fraction(15,13)
def index(a,b):
 return prod((Fraction(p+1,p) for p in a),start=Fraction(1))*prod((Fraction(p*p+p+1,p*p) for p in b),start=Fraction(1))
# s=0 is impossible by parity; sigma(V)≡1 mod3 forces s even.
for s in (2,8,10):assert index(one[:s],two[:10-s])<target
assert (47*47+47+1)==37*61
# s=6: either singleton 61 is absent, or square 47 is absent.
for a,b in (([p for p in one if p!=61][:6],two[:4]),(one[:6],[p for p in two if p!=47][:4])):assert index(a,b)<target
# s=4: 47² forced; hence 61 forbidden. 43,67,73 singletons and 47,59,71 squares forced.
assert index(one[:4],[p for p in two if p!=47][:6])<target
for x in (43,67,73):assert index([p for p in one if p not in (61,x)][:4],two[:6])<target
for x in (47,59,71):assert index([p for p in one if p!=61][:4],[p for p in two if p!=x][:6])<target
I=index([43,67,73],[47,59,71,83,89,101]);cap=I/(target-I)
assert cap==Fraction(67692419405066682594993269216,377111804598682974085243279) and 179<cap<180
candidates=[p for p in primerange(103,180) if gcd(p+1,3*5*7)==1]
assert candidates==[103,127,151,157,163]
assert 43+1==4*11 and 67+1==4*17 and 73+1==2*37
assert 47**2+47+1==37*61 and 59**2+59+1==3541
witnesses={103:37,127:11,151:11,157:3541,163:17}
for r,l in witnesses.items():
 assert all(l%d for d in range(2,isqrt(l)+1))
 assert kronecker_symbol(-105*43*67*73*r,l)==-1
print('s=0 excluded by parity; s=2,8,10 by saturation; s=6 by 61|σ(47²)')
print('s=4 mandatory singleton 43,67,73; square 47,59,71; fourth-singleton cap:',cap)
print('fourth singleton, inert prime output:',witnesses)
print('No E=42 solution in rank 10 with exponents in {1,2}.')
