# Check the last-prime-power lemma for a*sigma(K) = (a+1)K - 1 against brute force, several a.
# Lemma: for A with g = (a+1)A - a sigma(A) >= 2 and prime p not dividing A, e >= 1:
#   K = A p^e solves  iff  p = 1 + floor(a sigma(A)/g), h = a sigma(A) mod g >= 1, sigma(p^(e-1)) = (g-1)/h.
# For g = 1 (A itself a solution): K = A p^e solves iff p = a sigma(A) + 1 (any e).
import numpy as np
from sympy import factorint, isprime
X=2_000_000
s=np.zeros(X+1,dtype=np.int64)
for d in range(1,X+1): s[d::d]+=d
def lemma(A,sA,a,p,e):
    g=(a+1)*A-a*sA
    if g<1: return False
    if g==1: return p==a*sA+1
    h=(a*sA)%g
    if p!=1+(a*sA)//g or h==0 or (g-1)%h: return False
    d=(g-1)//h
    return d==(p**e-1)//(p-1)
tot=0;agree=0
for a in (1,2,3,4,5,6,8,12,104):
    sols=[K for K in range(2,X+1) if a*int(s[K])==(a+1)*K-1]
    for K in range(2,X+1):
        f=factorint(K) if (a*int(s[K])-(a+1)*K+1)==0 or K%997==0 else None
        if f is None: continue
        for p,e in f.items():
            A=K//p**e
            L=lemma(A,int(s[A]),a,p,e); B=(a*int(s[K])==(a+1)*K-1)
            tot+=1; agree+= (L==B)
            assert L==B,(a,K,p,e)
    print(f"a={a}: brute-force solutions <= {X}: {sols[:12]}{'...' if len(sols)>12 else ''}")
print(f"lemma agrees with brute force on {agree}/{tot} (K,p^e) tests")
