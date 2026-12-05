from itertools import product
from math import gcd
from fractions import Fraction
P=(3,11,13,23,29,31); starts=(12,4,6,4,4,6)
L=2*Fraction(524308,524309)**2
c=0;mins=[999]*6;w={}
for es2 in product(range(5), repeat=5):
 es=(starts[0]+2*es2[0],4,*(starts[i]+2*es2[i-1] for i in range(2,6)))
 y=1;s=1
 for p,e in zip(P,es):y*=p**e;s*=(p**(e+1)-1)//(p-1)
 if not L<Fraction(s,y)<2:continue
 if 18%gcd(y,s):continue
 c+=1
 for i,e in enumerate(es):
  if e<mins[i]:mins[i]=e;w[i]=(es,y,s,gcd(y,s))
print('E18, exponents each from minimum through minimum+8; accepted',c,'component minima',mins)
for i in sorted(w):print(i,w[i])
