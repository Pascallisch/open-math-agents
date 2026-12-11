"""POSCA-07: test whether the admissible central E can always be chosen with 2u - h = +-2^a.
u runs over the odd integers with m-D < g u < m and g|E (E=gu); h=S/g. Also record which +-2^a works and the j index."""
import numpy as np, sys
from math import gcd
from collections import Counter
N=int(sys.argv[1])
s=np.zeros(N+1,dtype=np.int64)
for d in range(1,N+1,2): s[d::2*d]+=d
def pm2(c):
    c=abs(c); return c>0 and (c&(c-1))==0
st=Counter(); fails=[]
for m in range(105,N+1,210):
    S=int(s[m])
    if S>=2*m or m%25==0 or m%49==0: continue
    if not (m%9==0 or m%11==0 or m%13==0): continue
    D=2*m-S; T=S-m; g=gcd(D,S); h=S//g
    if D==6 or D==g: continue
    us=sorted([E//g for E in range(T+1,m) if E%12==6 and E%g==0], reverse=True)
    good=[(j,2*u-h) for j,u in enumerate(us) if pm2(2*u-h)]
    # every u with 2u-h = +-2^a must be coprime to h: check
    for j,u in enumerate(us):
        if pm2(2*u-h) and gcd(u,h)!=1: st['VIOLATION pm2 but not coprime']+=1
    if good:
        st['has +-2^a witness']+=1
        st['first such j=%d'%good[0][0] if good[0][0]<8 else 'first such j>=8']+=1
    else:
        st['NO +-2^a witness']+=1; fails.append((m,S,D,g,len(us)))
for k in sorted(st,key=str): print(k,st[k])
print(fails[:10])
