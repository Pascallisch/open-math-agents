from fractions import Fraction as F
from math import gcd, prod, isqrt
from pathlib import Path
import json

D=Path(__file__).resolve().parent
rows={r['core']:r for r in json.loads((D/'input-low-targets.json').read_text())}
P=[True]*(max(r['R'] for r in rows.values())+1)
P[0]=P[1]=False
for d in range(2,isqrt(len(P)-1)+1):
    if P[d]:
        for k in range(d*d,len(P),d):P[k]=False
hits={693:[6],2025:[1824,1827,1828,1834,1838,1842],2475:[7614],2805:[2442]}
counts={693:66,2025:193,2475:60,2805:273}
for c,cases in hits.items():
    ds=[x for x in range(1,c+1) if c%x==0]
    y={0}
    for x in ds:y|={t+x for t in y}
    S=sum(ds)
    lo,hi=rows[c]['Q'],rows[c]['R']
    pool=[q for q in range(lo,hi+1) if P[q] and c%q]
    for E in cases:
        assert E in rows[c]['low_exact_targets']
        p=[q for q in pool if E-q not in y]
        I=F(S,c)*prod(F(q,q-1) for q in p)
        # Removing the largest base gives the largest remaining index.
        assert len(p)==counts[c] and I>2 and I*F(p[-1]-1,p[-1])<=2
        lbs=[]
        obs=[l for l in ds if P[l] and E%l]
        for q in p:
            # For 693 use parity of each 2 mod 3 input from the divided exact equation.
            if c==693:
                e=1+(q%3==2)
            else:
                # Closed form geometric sums, no per-prime iteration of residues.
                e=next(j for j in range(1,51) if (E%2==0 or j%2==0) and
                       gcd((q**(j+1)-1)//(q-1),prod(obs))==1)
            lbs.append(e)
        M=c*prod(q**e for q,e in zip(p,lbs))
        X=S*prod((q**(e+1)-1)//(q-1) for q,e in zip(p,lbs))-2*M
        assert X>E
        print(c,E,len(p),'verified')
        if c==693:
            assert (c,S)==(693,1248) and 208%3==1 and 231%3==0
            assert p==pool and lbs.count(2)==34 and lbs.count(1)==32
            proper={0}
            for x in ds[:-1]:proper|={t+x for t in proper}
            assert all(x in proper for x in range(68,488))
            assert S-c==555 and all(x in proper for x in range(60,496))
            f=60
            W=555-2*f+1
            assert W==436
            assert p[0]+p[1]-p[-1]<=W
            A=f+p[0]
            assert A==499
            assert W+(len(p)-2)*p[0]>=max(c,ds[1]*p[0])
            # Comparable-shell complete rows with all exponents, no finite height.
            beta=1+F((len(p)-1)*lo,hi)
            delta=max(x-sum(ds[:i]) for i,x in enumerate(ds[:-1]))
            assert hi<=2*lo and beta>=max(l for l in ds if P[l])
            assert (S-1)*beta>=hi*max(1,delta) and c*prod(p)>A
            assert [h for h in range(1,A) if h%gcd(S,2*c)==0 and h not in y]==[6]
            print('693 complete shell at every positive excess',lo,hi,'anchor',A,'proper gap',delta)
