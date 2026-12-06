from sympy import isprime,divisor_sigma,factorint
from fractions import Fraction as F
from math import prod
A,B,C=17,11,8
primes=sorted({2**a*3**b*5**c-1 for a in range(1,A) for b in range(B) for c in range(C) if 2**a*3**b*5**c-1 not in (3,5,7) and isprime(2**a*3**b*5**c-1)})
tail=F(15,2*2**A)+F(15,4*3**B)+F(15,4*5**C)
upper=F(400,343)*prod((F(p+1,p) for p in primes),start=F(1))/(1-tail)
assert len(primes)==280 and max(primes)<2**40 and upper<2
print('prime count',len(primes),'tail',float(tail),'cube7 no3 no5 index upper',float(upper))
controls=[(945,[27,3]),(56595,[1715,245,49,1]),(25245,[935,297,99,15,3,1]),(2438576679,[84088851,15146439,245157,6061,133,1]),(18517084090024135,[115012944658535,1235048628695,2353907815,7154735,1855,95]),(1983565287,[12964479,1199979,16269,667,31,1])]
for n,parts in controls:
 sigma=int(divisor_sigma(n));E=sigma-2*n
 assert E>0 and sum(parts)==E and len(parts)==len(set(parts)) and all(n%d==0 and d<n for d in parts)
 assert set(factorint(sigma))<={2,3,5}
 print('control',n,'sigma',sigma,'excess',E,'parts',parts)
