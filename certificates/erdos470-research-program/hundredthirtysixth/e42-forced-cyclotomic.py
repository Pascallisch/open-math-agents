#!/usr/bin/env python3
from sympy import factorint,isprime,legendre_symbol
p,v=43,5
f=sum(p**j for j in range(v))
assert f==3500201 and isprime(f)
assert f%3==2 and f%(6*v)==2*v+1
assert pow(p,v,f)==1 and p%f!=1
assert legendre_symbol((-105)%f,f)==1
print('Φ5(43)=',f,'prime:',isprime(f),'residue mod 30:',f%30,'(−105/ℓ):',legendre_symbol((-105)%f,f))
# An additional supplier where the mandatory output is not itself the full cyclotomic value.
p=67; f=sum(p**j for j in range(v)); fac=factorint(f)
selected=[l for l,e in fac.items() if l%3==2 and e%2]
assert fac=={761:1,26881:1} and selected==[761]
assert 761%30==11
print('Φ5(67)=',f,'factors:',fac,'mandatory odd-valuation output:',selected)
