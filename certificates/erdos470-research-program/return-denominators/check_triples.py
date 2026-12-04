"""Check the local counts and the elliptic model of the three-factor congruence."""
from math import gcd, isqrt
from sympy import symbols, expand, rem, discriminant, primerange

x,y=symbols('x y')
f=x**4-2*x**3-5*x**2-2*x+1
assert discriminant(f,x)==-2**10*7
t=y+x*x-x-3
v=4*t*x-2*t-8
# Integral Weierstrass equation V²+(X-1)V=X³.
X=t/2+1
V=(v-2*t)/8
assert rem(expand(V*V+(X-1)*V-X**3),y*y-f,y)==0
assert expand((x+1)*(4*x*x-3*x+1))==4*x**3+x*x-2*x+1
for level in (3,5,7,11,13,17,19,23,29,31,49,121,169):
    roots=0
    for r in range(1,level):
        if gcd(r*(r+1),level)!=1:
            continue
        for s in range(1,level):
            if gcd(s*(s+1),level)!=1:
                continue
            u=pow(r*s,-1,level)
            if (r+1)*(s+1)*(u+1)%level==1:
                roots+=1
    if level in (3,5,49):assert roots==0
    if level==7:assert roots==1
    if level==121:assert roots==11*6
    if level==169:assert roots==13*12
    if level<49:
        e=1+sum((b*b+(a-1)*b-a**3)%level==0 for a in range(level) for b in range(level))
        if level!=7:assert roots==e-6
    print('modulus',level,'ordered triples',roots)
# The 2-isogeny descent on the dual rules out the class -1 at 2.
residues={(-a**4+22*a*a*b*b+7*b**4)%16 for a in range(16) for b in range(16) if (a|b)&1}
assert residues.isdisjoint({i*i%16 for i in range(16)})
print('primitive dual quartic residues mod 16',sorted(residues))
