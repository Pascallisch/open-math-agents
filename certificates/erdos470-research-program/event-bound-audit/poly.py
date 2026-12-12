# Rank-polynomial telescoping factor via ordered distinct odd primes. Exact rational checks.
import sys, time
from fractions import Fraction
from math import comb, gcd
from events import *
LIM=int(sys.argv[1])
def odd_primes(n):
    ps=[]; c=3
    while len(ps)<n:
        if all(c%q for q in ps if q*q<=c): ps.append(c)
        c+=2
    return ps
QP=odd_primes(60)
def A(m):  # product of q/(q-1) over the m smallest odd primes
    r=Fraction(1)
    for q in QP[:m]: r*=Fraction(q,q-1)
    return r
def Aodd(m):  # product over the m smallest odd integers >=3 : 3/2*5/4*...
    r=Fraction(1)
    for t in range(1,m+1): r*=Fraction(2*t+1,2*t)
    return r
print("k | A_(k-1) | odd-integer product | (2k-2 choose k-1)(2k-1)/4^(k-1) | 2k-1 | old 2^(k-1)")
for k in range(1,21):
    m=k-1
    formula=Fraction((2*m+1)*comb(2*m,m),4**m)
    assert Aodd(m)==formula and A(m)<=Aodd(m)<=2*k-1
    print(k, float(A(m)), float(Aodd(m)), float(formula), 2*k-1, 2**(k-1))
# Checks on all odd N<=LIM: improved error bound |R-I(N)| <= k*A_(k-1)/(x-1), and comparison with M=k 2^(k-1)
spf=list(range(LIM+1))
i=3
while i*i<=LIM:
    if spf[i]==i:
        for j in range(i*i,LIM+1,2*i):
            if spf[j]==j: spf[j]=i
    i+=2
def fs(n):
    f=[]
    while n>1:
        p=spf[n]; a=0
        while n%p==0: n//=p; a+=1
        f.append((p,a))
    return f
sig=[0]*(LIM+1)
for d in range(1,LIM+1):
    for t in range(d,LIM+1,d): sig[t]+=d
st=dict(N=0,cuts=0,poly_err_fail=0,ordered_err_fail=0,poly_ge_old=0,cofactor_fail=0)
t0=time.time()
for N in range(3,LIM+1,2):
    fac=fs(N); k=len(fac); S=sig[N]; st['N']+=1
    # ordered primes check p_i >= q_i
    for idx,(p,a) in enumerate(fac): assert p>=QP[idx]
    Mp=k*A(k-1); Mold=k*2**(k-1)
    if Mp>Mold: st['poly_ge_old']+=1
    for x in events(fac):
        U,D,ex,pa,un=state(fac,x); st['cuts']+=1
        # |S/N - U/D| <= Mp/(x-1)
        if abs(S*D-U*N)*(x-1)*Mp.denominator > Mp.numerator*N*D: st['poly_err_fail']+=1
        # per-block cofactor bound: product of the other blocks' p/(p-1) <= A_(k-1)
        for jj,(p,a) in enumerate(fac):
            cof=Fraction(1)
            for ii,(q,b) in enumerate(fac):
                if ii!=jj: cof*=Fraction(q,q-1)
            if cof>A(k-1): st['cofactor_fail']+=1
print(st,'secs',round(time.time()-t0,1))
