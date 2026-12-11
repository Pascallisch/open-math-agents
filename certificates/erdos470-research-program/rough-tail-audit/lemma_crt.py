"""POSCA-07 structural follow-up: constructive proof ingredients for the central-window lemma.
Under the structural hypotheses (m odd, 3|m, 48|S, D = 6 mod 12, D >= 18):
 A. g := gcd(D,S) = 2 gcd(m,S); g = 6 mod 12 (since 3|m and ...), and m = g/2 or 0 mod g?  checked.
 B. central candidates E = 6 mod 12 in (T, m) are exactly m-3, m-15, m-27, ... (step 12) above T.
 C. If D != g then g <= D/3 and either E=m-3 or E=m-15 is admissible (checked), via gcd(m-3,S) | 6 and gcd(m-15,S) | 30.
Exact checks on all structural deficient odd m <= N (105|m, 25!|m, 49!|m, one of 9,11,13|m)."""
import numpy as np, sys
from math import gcd
N=int(sys.argv[1])
s=np.zeros(N+1,dtype=np.int64)
for d in range(1,N+1,2): s[d::2*d]+=d
from collections import Counter
stats=Counter(); bad=[]
for m in range(105,N+1,210):
    S=int(s[m])
    if S>=2*m or m%25==0 or m%49==0: continue
    if not (m%9==0 or m%11==0 or m%13==0): continue
    D=2*m-S; T=S-m; g=gcd(D,S)
    stats['all']+=1
    if g%12!=6: bad.append((m,'g not 6 mod 12',g))
    if m % g not in (0, g//2): bad.append((m,'m mod g', m%g, g))
    # B
    cand=list(range(m-3, T, -12))
    if cand != [E for E in range(T+1,m) if E%12==6][::-1]: bad.append((m,'candidate list mismatch'))
    if D<18: stats['D<18']+=1; continue
    stats['D>=18']+=1
    # gcd structure
    if gcd(m-3,S) % 6 or 6 % gcd(m-3,S): bad.append((m,'gcd(m-3,S) != 6', gcd(m-3,S)))
    gm15=gcd(m-15,S)
    if 30 % gm15: bad.append((m,'gcd(m-15,S) does not divide 30', gm15))
    if D==g:
        stats['D=g']+=1
        if m % g != g//2: bad.append((m,'D=g but m != g/2 mod g'))
        if any(gcd(E,S)==g for E in cand): bad.append((m,'D=g but admissible exists'))
    else:
        stats['D!=g']+=1
        if g > D//3: bad.append((m,'g > D/3', g, D))
        a3 = (m-3 > T) and gcd(m-3,S)==g
        a15 = (m-15 > T) and gcd(m-15,S)==g
        if a3: stats['m-3 works']+=1
        elif a15: stats['m-15 works (m-3 fails)']+=1
        else: bad.append((m,'neither m-3 nor m-15 admissible', S, D, g, gcd(m-3,S), gcd(m-15,S)))
        # also D=g case excluded: check m-15>T when g<=D/3 and D>=18 -> D>=30
for k,v in stats.items(): print(k, v)
print('bad:', len(bad))
for b in bad[:20]: print(b)
