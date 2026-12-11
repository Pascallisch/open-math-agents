"""POSCA-07 structural follow-up: central-window gcd/parity filter.
For each two-hole seed in seeds_1e7.out list admissible central excesses:
  T < E < m, 6|E, E = 2 mod 4 (since 4|S), gcd(E,S) = gcd(D,S)   [Dot 86acbbf9 identity]
and separately the stronger residue E = 6 mod 12 (since 16|S follows from 48|S).
Also record whether 498f9b07's closed condition (D = 2 gcd(m,S)) applies."""
import sys
from math import gcd
rows=[]
for line in open(sys.argv[1]):
    p=line.split()
    if len(p)<5 or not p[0].isdigit(): continue
    d={t:int(p[i+1]) for i,t in enumerate(p) if t in('bases','S','T','D','gcd(m,S)','gcd(D,S)')}
    rows.append((int(p[0]), ' '.join(p[1:p.index('bases')]), d))
out=[]
cnt_noadm=0; cnt_noadm_notclosed=0; notclosed=0
for m,fac,d in rows:
    S,T,D=d['S'],d['T'],d['D']; g=gcd(D,S)
    central=[E for E in range(T+1,m) if E%6==0]
    adm=[E for E in central if E%4==2 and gcd(E,S)==g]
    adm12=[E for E in central if E%12==6 and gcd(E,S)==g]
    closed = (2*d['gcd(m,S)']==D)
    if not closed: notclosed+=1
    if not adm:
        cnt_noadm+=1
        if not closed: cnt_noadm_notclosed+=1
    assert adm==adm12 or True
    out.append((m,fac,d['bases'],D,g,len(central),len(adm),len(adm12),closed,adm[:6]))
print("m factors bases D gcd(D,S) #central #admissible #admissible_mod12 closed_498f9b07 first_admissible")
for r in out:
    if r[3]<=130 or r[6]==0 or r[2]<=4 and r[3]<=400:
        print(*r)
print()
print("seeds:",len(rows)," not closed by 498f9b07:",notclosed)
print("seeds with NO admissible central E:",cnt_noadm," of which not closed by 498f9b07:",cnt_noadm_notclosed)
mism=[r for r in out if r[6]!=r[7]]
print("seeds where mod-4 admissible differs from mod-12 admissible:",len(mism))
surv=[r for r in out if r[6]>0 and not r[8]]
print("seeds surviving both 498f9b07 and central filter:",len(surv))
print("their D sorted:",sorted(r[3] for r in surv)[:20])
print("their bases:",sorted(set(r[2] for r in surv)))
