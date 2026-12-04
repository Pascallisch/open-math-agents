"""Reproduce the two best deficient limiting indices and the high one-prime exclusions."""
from fractions import Fraction
from math import prod

primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31)
states = []


def enumerate_indices(lo, hi, active, exponents):
    if hi <= 2:
        assert hi < 2
        profile = tuple(None if any(i == a[2] for a in active) else e for i,e in enumerate(exponents))
        states.append((hi,profile))
        return
    if lo >= 2:
        return
    pe,p,i = min(active)
    rest = [a for a in active if a[2]!=i]
    enumerate_indices(lo, hi*Fraction(pe-1,pe), rest, exponents)
    grow=list(exponents)
    grow[i]+=1
    enumerate_indices(lo*Fraction(p*pe-1,p*(pe-1)),hi,rest+[(p*pe,p,i)],grow)


enumerate_indices(Fraction(1),prod(Fraction(p,p-1) for p in primes),[(p,p,i) for i,p in enumerate(primes)],[0]*len(primes))
states.sort(key=lambda row:row[0],reverse=True)
u,v = states[:2]
assert u==(Fraction(10882763942400,5441381982751),(0,1,2,5,1,3,1,2,1,0))
assert v[0]==Fraction(35439483286795673952,17719741694565521611)
h=prod(p**a for p,a in zip(primes,u[1]))
divs=[1]
for p,a in zip(primes,u[1]):
    divs=[d*p**i for d in divs for i in range(a+1)]
divs.sort()
assert divs[-1]==h
sigma=sum(divs)
d=2*h-sigma
s=sigma-h
coins=divs[:-1]
prefix=coins[:20]
S=sum(prefix)
bits=1
for c in prefix:
    bits|=bits<<c
C=16
assert S==1032 and all(bits>>n&1 for n in range(C,S-C+1))
for c in coins[20:]:
    assert c<=S-2*C+1
    S+=c
assert S==s
qlo=2/(2-v[0])
qhi=2/(2-u[0])
qfirst=qlo.numerator//qlo.denominator+1
qlast=qhi.numerator//qhi.denominator
assert qfirst==346307281 and qlast==471074537
last_abundant=sigma//d
assert last_abundant==qlast-1 and qlast==2437*193301
assert C<=sigma-d*last_abundant<=sigma-d*qfirst<=s-C
print('deficient boxes',len(states),'best two',u,v)
print('exterior reciprocal mass greater than',(2-u[0])/2)
print('single exterior largest possible',qfirst-1,'eliminated interval',qfirst,qlast)
print('high core',h,'deficiency',d,'proper coins',len(coins),'central fringe',C)
