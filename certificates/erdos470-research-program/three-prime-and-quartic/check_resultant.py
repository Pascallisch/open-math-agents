"""Force exact equalities with shifted constants to test every sign and divisor."""
from math import gcd
from sympy import divisor_sigma, factorint
import json
import sys

checks=odd_checks=0
for u in range(4,151):
    for k,a,b,c in [(5,3,6,-8),(-2,7,-3,5),(7,2,4,1)]:
        t=u*u-k
        d=a*int(divisor_sigma(t))-b*t-c*u
        for p,e in factorint(t).items():
            h=t//p**e
            v=(p**(e+1)-1)//(p-1)
            assert ((b*h+d*p)**2-c*c*p*(h+k*p))%v==0
            checks+=1
            if e%2:
                assert ((d-b*h)**2-c*c*(k-h))%(p+1)==0
                odd_checks+=1
print('exact shifted-equation prime-power checks',checks,'odd-exponent checks',odd_checks)
j=json.load(open(sys.argv[1]))
p=j['t'];h=j['H']
residue=4*(9*h*h-38*h+1)%(p+1)
assert residue and residue< p
print('five-prime control fails odd-exponent divisibility with residue',residue)
