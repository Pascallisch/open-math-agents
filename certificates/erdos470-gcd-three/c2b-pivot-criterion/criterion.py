# Exact first-row failure criterion vs brute force, for all fresh primes p <= min(M, L), a = 1.
# Prediction: P(Mp) has a center hole iff some low hole h of A(M) has
#   2p > s - h  and  ( 0 < p - h < M - s   or   p - h - (M - s) in H ).
# (The 'if' direction is proved; this script tests the 'only if' direction on actual cores.)
import sys
from sympy import divisors, primerange
def ssum(ds):
    b=1
    for z in ds: b|=b<<z
    return b
cores=[]
for M in range(15,3000,2):
    ds=divisors(M); A=ssum(ds[:-1]); s=sum(ds[:-1])
    if s<20 or A&3!=3: continue
    h=((1<<(s+1))-1)^A; holes=[i for i in range(s+1) if h>>i&1]
    if not all(y-x>=3 for x,y in zip(holes,holes[1:])): continue
    H=[x for x in holes if x<=s//2]; F=max(H)+1 if H else 0; L=s-2*F+1
    if L>=3: cores.append((M,ds,A,s,H,F,L))
tot=agree=0; mism=[]; fails=0
for (M,ds,A,s,H,F,L) in cores:
    Hs=set(H); gap=M-s
    for p in primerange(3,min(M,L)+1):
        if M%p==0: continue
        nd=sorted(ds+[p*d for d in ds]); PA=ssum(nd[:-1]); K=sum(nd[:-1])
        cen=((1<<(K-2*F+1))-1)<<F
        actual = (cen & ~PA)!=0
        pred = any(2*p>s-h and (0<p-h<gap or (p-h-gap) in Hs) for h in H)
        tot+=1; agree+=(actual==pred); fails+=actual
        if actual!=pred: mism.append((M,p,actual,pred))
print("cores",len(cores),"primes tested",tot,"actual failures",fails,"agreement",agree,"mismatches",len(mism))
print(mism[:30])
