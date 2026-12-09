"""Planted: toy deficient A (odd, D=2A-σ(A)>0), primes q (~1e7..1e9) and R, pairs (2,3),(3,2); d := 2A q^a R^c - σ(A)σ(q^a)σ(R^c)
(planted constant); qsieve.scan on [q-W/2, q+W/2] with moduli = prime powers coprime... (any, q,R > all moduli) must find (q,R).
Must-fail: same box with d+2 (wrong constant) must not report (q,R)."""
import random, sympy, time
from qsieve import *
from sympy import divisor_sigma
random.seed(11)
mods=[]
for p in sympy.primerange(2,400):
    k=1
    while p**(k+1)<=450: k+=1
    mods.append(p**k)
ok=bad=mf=0; t=time.time()
for trial in range(60):
    while True:
        A=random.randrange(1,3000,2); s=int(divisor_sigma(A)); D=2*A-s
        if D>0: break
    a,c=random.choice([(2,3),(3,2)])
    q=int(sympy.nextprime(random.randrange(10**7,10**9))); R=int(sympy.nextprime(random.randrange(q,10*q)))
    if gcd(A,q*R)!=1: continue
    d=2*A*q**a*R**c-s*S(q,a)*S(R,c)
    W=1<<random.randrange(14,21); lo=q-random.randrange(W); hi=lo+W
    n1,n3,h=scan(A,s,D,a,c,d,lo,hi,mods)
    if isinstance(h,list) and (q,R) in h: ok+=1
    else: bad+=1; print('PLANTED MISS',A,a,c,q,R,n1,n3,h)
    n1b,n3b,h2=scan(A,s,D,a,c,d+2,lo,hi,mods)
    if isinstance(h2,list) and (q,R) in h2: mf+=1; print('MUSTFAIL LEAK',A,q)
print('planted found',ok,'missed',bad,'| must-fail leaks',mf,'| %.1fs'%(time.time()-t))
