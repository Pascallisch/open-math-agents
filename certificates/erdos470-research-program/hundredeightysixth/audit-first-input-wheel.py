"""Independent quotient residues using segmented trial marking and final pair CRT."""
from math import gcd,isqrt
from sympy import primerange
B=9*313*17047**4*2159636974787**2
Z=13*157*95467*84453435623223761*48854911779665276071
assert B%32==9 and gcd(B,Z)==1
M=B*Z
inv=pow(B,-1,Z); step=pow(M,-1,32)
count=0;best=None
for q in primerange(69,1_000_001):
    if gcd(q,M)>1:continue
    F=(pow(q,313,B*(q-1))-1)//(q-1)
    if gcd(F,B)>1:continue
    x=(-4*q*pow(F,-1,B))%B
    y=(-4*(q-1)*pow(q,-312,Z))%Z
    z=x+B*((y-x)*inv%Z)
    h=z+M*((13-z)*step%32)
    if best is None or (h,q)<best:best=(h,q)
    count+=1
assert count==78219
assert best==(1404311853942628471968598963183387443234697540041432763774692579648754532800082617006957,924419)
print(count,'eligible marked primes; minimum quotient digits',len(str(best[0])), 'at',best[1])
