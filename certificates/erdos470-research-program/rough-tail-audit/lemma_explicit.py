"""POSCA-07 explicit lemma check.
Under (H) (m odd deficient, 105|m, 5||m, 7||m, one of 9,11,13|m), D>=18, D != g=gcd(D,S):
  both E+ = S/2 + g and E- = S/2 - g lie in (T, m), satisfy E = 6 mod 12 and gcd(E, S) = g.
Checks also: S/2 = 0 mod 24; and the key divisibility facts g | S/2, 2g does not divide S/2 +- g."""
import numpy as np, sys
from math import gcd
from collections import Counter
N=int(sys.argv[1])
s=np.zeros(N+1,dtype=np.int64)
for d in range(1,N+1,2): s[d::2*d]+=d
st=Counter(); bad=[]
for m in range(105,N+1,210):
    S=int(s[m])
    if S>=2*m or m%25==0 or m%49==0: continue
    if not (m%9==0 or m%11==0 or m%13==0): continue
    D=2*m-S; T=S-m; g=gcd(D,S)
    if (S//2)%24: bad.append((m,'S/2 not 0 mod 24'))
    if D<18 or D==g:
        st['excluded D=6 or D=g']+=1; continue
    st['tested']+=1
    if (S//2)%g: bad.append((m,'g !| S/2'))
    for E in (S//2+g, S//2-g):
        if (E)%(2*g)==0: bad.append((m,'2g | S/2+-g'))
        if not (T<E<m): bad.append((m,'outside'))
        if E%12!=6: bad.append((m,'residue'))
        if gcd(E,S)!=g: bad.append((m,'gcd'))
print(dict(st)); print('violations', len(bad), bad[:5])
