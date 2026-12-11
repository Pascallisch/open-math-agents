"""POSCA-07 structural follow-up.
Lemma candidate: under 48|S, D = 6 mod 12, D>=18, the central window (T,m) contains an
E = 6 mod 12 with gcd(E,S) = gcd(D,S)  iff  D != gcd(D,S)  (i.e. iff D does not divide S).
Test on all odd deficient structural m <= N (105|m, 5||m, 7||m, one of 9,11,13|m, D>=18),
regardless of the bank, and report exceptions."""
import numpy as np, sys
from math import gcd
N=int(sys.argv[1])
s=np.zeros(N+1,dtype=np.int64)
for d in range(1,N+1,2): s[d::2*d]+=d
exc=[]; n=0; n_div=0; n_nondiv_empty=0
for m in range(105,N+1,210):
    S=int(s[m])
    if S>=2*m or m%25==0 or m%49==0: continue
    if not (m%9==0 or m%11==0 or m%13==0): continue
    D=2*m-S; T=S-m
    if D<18: continue
    assert S%48==0 and D%12==6
    n+=1
    g=gcd(D,S)
    # admissible: E = 6 mod 12 in (T, m) with gcd(E,S) = g
    start=T+1
    E0=start + (6-start)%12
    adm=[E for E in range(E0,m,12) if gcd(E,S)==g]
    divides = (D%g==0 and D==g)
    if divides: n_div+=1
    if divides and adm: exc.append((m,'D=g but admissible',adm[:3]))
    if (not divides) and not adm:
        n_nondiv_empty+=1; exc.append((m,'D!=g but none admissible',S,D,g))
print("structural deficient m tested:",n," with D=gcd(D,S):",n_div," exceptions:",len(exc))
for e in exc[:20]: print(e)
