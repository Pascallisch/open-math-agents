"""POSCA-07 structural lemma checks (exact).
Setting: m odd deficient, 105|m, 5||m, 7||m, one of 9,11,13 | m; S=sigma(m), T=S-m, D=m-T, g=gcd(D,S).
Claims checked on every such m <= N:
 (1) 48|S, D = 6 mod 12, g = 2 gcd(m,S), g = 6 mod 12.
 (2) gcd(m-D/2, S) = gcd(S/2, S) = S/2.
 (3) central E = 6 mod 12 in (T, m) exist iff D >= 18 (for D=6 the only central multiple of 6 is m-3 = S/2 = 0 mod 4).
 (4) if D = g: m = g/2 mod g, no admissible central E.
 (5) if D != g and D >= 18: m != g/2 mod g, and an admissible central E exists; record its position.
Also prints the case split m mod g for D != g."""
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
    D=2*m-S; T=S-m; g=gcd(D,S); st['tested']+=1
    if not (S%48==0 and D%12==6 and g==2*gcd(m,S) and g%12==6): bad.append((m,'(1)'))
    if D%2==0 and gcd(m-D//2,S)!=S//2: bad.append((m,'(2)'))
    c6=[E for E in range(T+1,m) if E%6==0]
    c12=[E for E in c6 if E%12==6]
    if D==6:
        st['D=6']+=1
        if c6!=[m-3] or c12: bad.append((m,'(3) D=6'))
        continue
    if not c12: bad.append((m,'(3) no mod12 candidate'))
    adm=[E for E in c12 if gcd(E,S)==g]
    if D==g:
        st['D=g']+=1
        if m%g != g//2: bad.append((m,'(4) m mod g'))
        if adm: bad.append((m,'(4) admissible'))
    else:
        st['D!=g']+=1
        if m%g == g//2: bad.append((m,'(5) m = g/2 mod g'))
        if not adm: bad.append((m,'(5) none admissible'))
        st['m mod g == 0' if m%g==0 else 'm mod g other']+=1
print(dict(st)); print('violations:',len(bad)); print(bad[:10])
