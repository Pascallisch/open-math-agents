import numpy as np
from sympy import factorint, primefactors
N=20_000_000
s=np.ones(N+1,dtype=np.int64)
for d in range(2,N+1): s[d::d]+=d
s[0]=0
K=np.arange(N+1,dtype=np.int64)
for a in range(2,200,2):
    hits=np.nonzero((a*s==(a+1)*K-1)&(K>1))[0]
    for k in hits:
        f=factorint(int(k)); fl=max(primefactors(a+1))
        if len(f)>=2 and min(f)>fl: print(a,k,f,'floor',fl,flush=True)
