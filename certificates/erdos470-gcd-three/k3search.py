# Search for a 3-block counterexample to the layer lemma on h=1155:
# odd pairwise-coprime blocks a<b<c, coprime to 1155, total of layer divisors >= hQ
# (E>0), but E is not a sum sum_S e_S * prod_S with e_S in D (S proper), e_top in Dm.
import sys
from math import gcd
import numpy as np
divs=[d for d in range(1,1156) if 1155%d==0]
D=np.zeros(2305,bool); D[0]=1
for d in divs:
    D[d:]|=D[:-d].copy()
Dm=np.zeros(1150,bool); Dm[0]=1
for d in divs[:-1]:
    Dm[d:]|=Dm[:-d].copy()
Dl=np.flatnonzero(D); Dml=np.flatnonzero(Dm)
def rep(E,pos):
    # pos: list of (position, digitset array) ; bitset DP up to E
    S=np.zeros(E+1,bool); S[0]=1
    for P,dl in pos:
        if P>E: continue
        T=np.zeros(E+1,bool)
        for x in dl:
            s=x*P
            if s>E: break
            T[s:]|=S[:E+1-s]
        S=T
    return S[E]
EMAX=int(sys.argv[1]) if len(sys.argv)>1 else 3*10**6
ok=lambda n: n%2==1 and gcd(n,1155)==1
cnt=0; bad=[]
for a in range(385,1200):
    if not ok(a): continue
    for b in range(a+2,10**6,2):
        if not ok(b) or gcd(a,b)>1: continue
        # need some c>b with E>0: 384(1+a)(1+b)(1+c) > 385abc  <=> c*(385ab-384(1+a)(1+b)) < 384(1+a)(1+b)
        dl=385*a*b-384*(1+a)*(1+b)
        if dl>0 and 384*(1+a)*(1+b)//dl <= b: break
        cmax = 10**12 if dl<=0 else (384*(1+a)*(1+b)-1)//dl
        # only E<=EMAX: E = 6*(384(1+a)(1+b)(1+c)-385abc) = 6*(384(1+a)(1+b) - c*dl)
        if dl<=0: continue   # pair already abundant: then E grows with c; skip (pair case)
        cmin = max(b+2, -(-(384*(1+a)*(1+b) - EMAX//6)//dl))
        for c in range(cmin|1, cmax+1, 2):
            if not ok(c) or gcd(a,c)>1 or gcd(b,c)>1: continue
            E=6*(384*(1+a)*(1+b)-c*dl)
            if E<=0 or E>EMAX: continue
            cnt+=1
            if E<=2304: continue   # always representable (E = 6 mod 12)
            pos=[(1,Dl),(a,Dl),(b,Dl),(c,Dl),(a*b,Dl),(a*c,Dl),(b*c,Dl),(a*b*c,Dml)]
            if not rep(E,pos):
                bad.append((a,b,c,E)); print("FAIL",a,b,c,E,flush=True)
print("triples checked",cnt,"failures",len(bad))
