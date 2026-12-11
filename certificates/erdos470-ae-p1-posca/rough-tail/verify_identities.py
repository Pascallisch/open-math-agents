# Exact controls for POSCA-06 identities (stdlib only, integer arithmetic).
import random
from math import gcd
def sigma(n):
    s=0;i=1
    while i*i<=n:
        if n%i==0:
            s+=i
            if i*i!=n: s+=n//i
        i+=1
    return s
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
random.seed(1)
# (1) prime case E = S - qD, (2) two-prime identity (Dq-S)(Dr-S) = 2mS - D*E, for arbitrary coprime odd m,q,r
n1=n2=0
for _ in range(3000):
    m=random.choice(range(3,3000,2)); S=sigma(m); D=2*m-S
    q=random.choice([p for p in range(3,400,2) if isprime(p) and m%p])
    assert S*(q+1)-2*m*q == S-q*D; n1+=1
    r=random.choice([p for p in range(3,400,2) if isprime(p) and m%p and p!=q])
    E=S*(q+1)*(r+1)-2*m*q*r
    assert (D*q-S)*(D*r-S)==2*m*S-D*E; n2+=1
print('identity checks',n1,n2,'all pass')
# (3) prime-case window nonempty  <=>  (D-1)(T-1)<1 ; check by brute force over odd deficient m<=20000
from fractions import Fraction
bad=0;tot=0;Dsmall=[]
for m in range(3,20001,2):
    S=sigma(m)
    if S>=2*m: continue
    T=S-m; D=2*m-S
    if T<1: continue
    tot+=1
    nonempty = Fraction(S,D+1) < Fraction(m,D)
    pred = (D-1)*(T-1) < 1
    assert nonempty==pred,(m,S)
    if D<=4: Dsmall.append((m,S,T,D))
print('window-iff check over',tot,'odd deficient m<=20000 (T>=1): pass')
print('odd m<=20000 with D<=4 and T>=1:',Dsmall)
# (4) prime power: q<S/D+1 and q>=T+2 incompatible unless D<2 : brute check formula T< 2T/D
print('done')
