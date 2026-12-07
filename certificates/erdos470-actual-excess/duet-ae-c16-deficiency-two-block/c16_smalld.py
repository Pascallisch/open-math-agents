# distinct cofactors R with small deficiency d = 2R - sigma(R) among pairs of odd strictly primitive abundant N <= X
import sys, numpy as np
from sympy import factorint
X=int(sys.argv[1]); sig=np.ones(X+1,dtype=np.int64)
for t in range(2,X+1): sig[t::t]+=t
S=lambda n:int(sig[n]); seen={}
for N in range(3,X+1,2):
    s=S(N)
    if s<=2*N: continue
    f=factorint(N)
    if any(S(N//p)>=2*(N//p) for p in f): continue
    ps=sorted(f)
    for i in range(len(ps)):
        for j in range(i+1,len(ps)):
            p,q=ps[i],ps[j]; R=N//(p**f[p]*q**f[q]); d=2*R-S(R)
            if d<=8: seen.setdefault((d,R),[]).append(N)
for (d,R),Ns in sorted(seen.items()): print('d',d,'R',R,factorint(R),'pairs',len(Ns),'e.g. N',Ns[0])
