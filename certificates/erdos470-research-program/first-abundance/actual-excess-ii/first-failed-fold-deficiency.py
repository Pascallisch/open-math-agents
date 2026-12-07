from fractions import Fraction
from math import gcd
H=7342932460058674499064847886545578558309897230761555231105065
S=14685864920117348851400778377823407739133798515858330806648832
d=2*H-S
assert d==146728917395267749377485995945664779655561298
assert d%12==6 and gcd(2*H,S)==6
assert Fraction(d+1907,H)<Fraction(1,10**16)
threshold=d//21+1
assert threshold==6987091304536559494165999806936418078836253
for n,valid in [(2,[6,18,30]),(3,[6,18,30,42,54])]:
 assert [x for x in range(6,20*n+1,12)]==valid
 print('remaining bases',n,'possible d under 10^14 bound',valid)
print('initial H deficiency',d,'initial-failure rank lower bound',threshold)
print('gcd(2H,sigmaH)',gcd(2*H,S),'alpha < 10^-16')
