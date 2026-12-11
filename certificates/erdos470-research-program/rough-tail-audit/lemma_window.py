"""POSCA-07 structural lemma: central-window admissibility.
Hypotheses (H): m odd deficient, 105|m, 5||m, 7||m, one of 9,11,13 divides m.  S=sigma(m), T=S-m, D=m-T, g=gcd(D,S).
Checks, for every m <= N satisfying (H):
 (1) 48|S, D=6 mod 12, g = 2gcd(m,S), g = 6 mod 12, m = g/2 mod g, D/g odd.
 (2) E in (T,m) with E = 6 mod 12 and g|E  <=>  E = g u with u odd; these u are consecutive odd integers,
     the largest being u1 = k if k odd, k-1 if k even, where k=(2m-g)/(2g); 2u1 = h + D/g - 1 (k odd) or h + D/g - 3 (k even), h=S/g.
 (3) gcd(gu, S) = g  <=>  gcd(u, S/g) = 1.
 (4) D=6 or D=g  <=>  no admissible central E.   (D=6: the only central multiple of 6 is m-3=S/2 = 0 mod 4.)
 (5) otherwise an admissible E exists; record the index j0 of the first admissible u = u1-2j (descending).
"""
import numpy as np, sys
from math import gcd
from collections import Counter
N=int(sys.argv[1])
s=np.zeros(N+1,dtype=np.int64)
for d in range(1,N+1,2): s[d::2*d]+=d
st=Counter(); bad=[]
def is_pm_pow2(c):
    c=abs(c); return c>0 and (c&(c-1))==0
for m in range(105,N+1,210):
    S=int(s[m])
    if S>=2*m or m%25==0 or m%49==0: continue
    if not (m%9==0 or m%11==0 or m%13==0): continue
    D=2*m-S; T=S-m; g=gcd(D,S); h=S//g; st['tested']+=1
    k=(2*m-g)//(2*g)
    if not(S%48==0 and D%12==6 and g==2*gcd(m,S) and g%12==6 and m%g==g//2 and (D//g)%2==1 and (2*m-g)%(2*g)==0): bad.append((m,1))
    us_all=[E for E in range(T+1,m) if E%12==6 and E%g==0]
    us=sorted([E//g for E in us_all], reverse=True)
    if any(u%2==0 for u in us): bad.append((m,'2a'))
    if us:
        u1=k if k%2 else k-1
        if us[0]!=u1 or any(us[i]-us[i+1]!=2 for i in range(len(us)-1)): bad.append((m,'2b'))
        if k%2 and 2*u1!=h+D//g-1: bad.append((m,'2c'))
        if not k%2 and 2*u1!=h+D//g-3: bad.append((m,'2d'))
        if not all(g*u>m-D and g*u<m for u in us): bad.append((m,'2e'))
    for u in us:
        if (gcd(g*u,S)==g) != (gcd(u,h)==1): bad.append((m,3))
    adm=[E for E in range(T+1,m) if E%12==6 and gcd(E,S)==g]
    if any(E%g for E in adm): bad.append((m,'3b'))
    excluded = (D==6 or D==g)
    if excluded:
        st['excluded (D=6 or D=g)']+=1
        if adm: bad.append((m,'4 excluded but admissible'))
        if D==6 and [E for E in range(T+1,m) if E%6==0]!=[m-3]: bad.append((m,'4 D=6'))
    else:
        st['D>=18 and D!=g']+=1
        if D<18: bad.append((m,'D<18 not excluded?'))
        if not adm: bad.append((m,'5 none admissible'))
        else:
            j0=next(j for j,u in enumerate(us) if gcd(u,h)==1)
            st[f'first admissible index j0={j0}' if j0<6 else 'j0>=6']+=1
            u=us[j0]
            if not is_pm_pow2(2*u-h): st['note: 2u-h at j0 not +-power of 2']+=1
            if not any(is_pm_pow2(2*u-h) and gcd(u,h)==1 for u in us): st['no admissible u with 2u-h = +-2^a']+=1
for kk in sorted(st, key=str): print(kk, st[kk])
print('violations', len(bad), bad[:10])
