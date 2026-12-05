"""Verify a genuine 4-terminal test with every 3-terminal product deficient."""
from fractions import Fraction
from math import prod
from sympy import isprime
X,Y,d,G,F=9405,29169504045,90,45,8
P,Q,R,T=1426064657,1944633617,3055852691,14260646570003
fac=((3,2),(5,1),(11,1),(19,1),(211,1),(14699,1),(P,1),(Q,1),(R,1),(T,1))
assert len({p for p,e in fac})==len(fac) and all(isprime(p) for p,e in fac)
assert prod(p**e for p,e in fac[:-4])==Y
sigma=lambda fs:prod(sum(p**i for i in range(e+1)) for p,e in fs)
S=sigma(fac[:-4])
assert S==2*Y-d and Y==X*211*14699
W=S-Y-2*F+1
eta=d*(P-Y//G+1)+2*F-1
C=min(Fraction(X-d,2),Y//G-1)
assert W>=2*P and d*P>W and eta>=P and Fraction(R,P)<=C<Fraction(T,P)
Z=Y*P*Q*R
DZ=2*Z-sigma(fac[:-1])
assert DZ==209608397761516576110 and 0<DZ+2*F-1<P*Q*R
N=Z*T
E=sigma(fac)-2*N
assert N==3525150657320408217755344682568736620462008535990165
assert E==494385626402169866756984670412740755670
coins=[452172178296904566972674327270706815805,41108426033342186747249277230384462085,
1019217171140383602001177155744403107,78849858939943931190184587348365193,
6851093588778698602622673466287655,101921717114016919015817889626433,
2008153778411555517682443159645,18344125218410633822684073735,
38619211108894704344860929,366882504368135495695593,2941544366401664106765,
112907763558851753593,9904189714560959455,343781807012875641,66343857704614095,
2075210714931057,128345819130027,2051588465935,332532348507,47060133681,
4278193971,307047411,138244095,180405,20045,633,171,3]
assert len(set(coins))==len(coins)==28
assert sum(coins)==E and all(0<v<N and N%v==0 for v in coins)
print('actual lopsided four-tail, all triple prefixes deficient:')
print('largest-index triple deficiency',DZ,'actual final excess',E,'coins',len(coins))
