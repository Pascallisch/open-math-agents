"""Exact audit of the director's hole deduction and of the frozen-base / fresh-prime thresholds,
and the gcd obstruction for a physical odd P with H|P and sigma(P)=2P-6 (P=V x^b M)."""
from fractions import Fraction as F
from math import prod
from sympy import primerange, n_order
V=[(3,2),(5,1),(7,1),(317,4),(967,1),(991,1),(997,1),(1033,1),(1051,1),(1087,1),(1951,1),(68311,1),(173592403,1)]
x=88494327859513
Hf=V+[(x,1)]
H=prod(p**e for p,e in Hf)
I=lambda p,e: F(p**(e+1)-1,(p-1)*p**e)
IH=prod([I(p,e) for p,e in Hf],start=F(1))
print('I(H)<2:',IH<2,' I(H)>1900/951:',IH>F(1900,951))
# fresh prime threshold: p fresh with I(H)(1+1/p)>=2 impossible in a deficient multiple
pstar=int(1/(2/IH-1)); print('fresh primes p <=',pstar,'are impossible (I(H)(1+1/p)>=2); check:',IH*(1+F(1,pstar))>=2, IH*(1+F(1,pstar+1))<2)
for p,e in Hf:
    grow=IH*I(p,e+1)/I(p,e)
    print(f'  raise {p}^{e}->{e+1}: I={"ABUNDANT(frozen)" if grow>=2 else "still deficient (can grow)"}')
divs=sorted(dv for dv in range(1,951,2) if H%dv==0)
print('H-divisors <=950:',divs,' total =',sum(divs))
# general P: every divisor <=950 of a deficient multiple P of H divides H
newp=[p for p in primerange(2,951) if H%p and IH*(1+F(1,p))<2]
print('fresh primes <=950 compatible with I(P)<2:',newp)
print('=> divisors of P that are <=950 are exactly',divs,'; all of their subset sums are <=941, so Sigma_P ∩ [942,950] is empty.')
# gcd obstruction for sigma(P)=2P-6: gcd(P,sigma P)=gcd(P,6)=3 and v3(sigma P)=1
Pprimes=[p for p,_ in Hf]
def bad_b(b):
    why=[]
    for l in Pprimes+[3]:
        if l==x: continue
        if x%l==1:
            if (b+1)%l==0: why.append(l)
        elif n_order(x%l,l) and (b+1)%n_order(x,l)==0: why.append(l)
    return sorted(set(why))
adm=[b for b in range(1,61) if not bad_b(b)]
print('b in 1..60 surviving the gcd/v3 test on sigma(x^b):',adm)
print('excluded examples:',{b:bad_b(b) for b in range(1,13) if bad_b(b)})
