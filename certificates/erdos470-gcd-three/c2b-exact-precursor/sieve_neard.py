import sys
import numpy as np
X=int(float(sys.argv[1])); DMAX=int(sys.argv[2])
sig=np.ones(X+1,dtype=np.int64)
for k in range(2,X+1):
    sig[k::k]+=k
C=10**7
for a in range(1,X+1,C):
    b=min(X+1,a+C)
    V=np.arange(a,b,dtype=np.int64)
    d=8633*V-8064*sig[a:b]
    m=(V%2==1)&(V%3!=0)&(V%5!=0)&(V%7!=0)&(V%89!=0)&(V%97!=0)&(d>0)&(d<=DMAX)
    for i in np.nonzero(m)[0]: print(int(V[i]),int(d[i]),flush=True)
print("done",X)
