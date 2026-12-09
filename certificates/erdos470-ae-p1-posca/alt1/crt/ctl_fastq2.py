"""Planted/must-fail controls (same generator as ctl_qsieve.py, seed 11) run on the numba fast path, plus agreement with numpy scan."""
import random, sympy, time
from math import gcd
from qsieve import S, scan
from fastq2 import scan_fast2 as scan_fast
from sympy import divisor_sigma
random.seed(11)
mods=[]
for p in sympy.primerange(2,400):
    k=1
    while p**(k+1)<=450: k+=1
    mods.append(p**k)
ok=bad=mf=agree=0; t=time.time()
for trial in range(60):
    while True:
        A=random.randrange(1,3000,2); s=int(divisor_sigma(A)); D=2*A-s
        if D>0: break
    a,c=random.choice([(2,3),(3,2)])
    q=int(sympy.nextprime(random.randrange(10**7,10**9))); R=int(sympy.nextprime(random.randrange(q,10*q)))
    if gcd(A,q*R)!=1: continue
    d=2*A*q**a*R**c-s*S(q,a)*S(R,c)
    W=1<<random.randrange(14,21); lo=q-random.randrange(W); hi=lo+W
    r=scan_fast(A,s,D,a,c,d,lo,hi,mods)
    if isinstance(r[2],list) and (q,R) in r[2]: ok+=1
    else: bad+=1; print('PLANTED MISS',A,a,c,q,R,r)
    r2=scan_fast(A,s,D,a,c,d+2,lo,hi,mods)
    if isinstance(r2[2],list) and (q,R) in r2[2]: mf+=1
    agree+= scan(A,s,D,a,c,d,lo,hi,mods)[1:]==r[1:]
print('FAST2 planted found',ok,'missed',bad,'| must-fail leaks',mf,'| survivors/hits agree with numpy',agree,'/',ok+bad,'| %.1fs'%(time.time()-t))
