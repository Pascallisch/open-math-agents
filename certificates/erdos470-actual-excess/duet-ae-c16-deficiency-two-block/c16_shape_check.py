# AE-C16.3 replay of the shape bound: if kappa_p < 0 (p the smaller prime), then K = 2R(p-1) - qk >= 1, so
# q < 2R(p-1)/k and N = R P q^b < R P (2R(p-1)/k)^b.  Checked on every pair of every odd strictly primitive
# abundant N <= X, and reported by exponent shape (a, b).
import sys, numpy as np
from sympy import factorint
X=int(sys.argv[1]); sig=np.ones(X+1,dtype=np.int64)
for t in range(2,X+1): sig[t::t]+=t
S=lambda n:int(sig[n]); n=0; shapes={}
for N in range(3,X+1,2):
    s=S(N)
    if s<=2*N: continue
    f=factorint(N)
    if any(S(N//r)>=2*(N//r) for r in f): continue
    ps=sorted(f)
    for i in range(len(ps)):
        for j in range(i+1,len(ps)):
            p,q=ps[i],ps[j]; a,b=f[p],f[q]; P=p**a; R=N//(P*q**b); sR=S(R); d=2*R-sR; k=p*d-2*R
            if k<=0: continue
            K=p*q*sR-2*(p-1)*(q-1)*R
            assert K==2*R*(p-1)-q*k and K>=1 and N*k**b<R*P*(2*R*(p-1))**b
            n+=1; shapes[(a,b)]=shapes.get((a,b),0)+1
print('X',X,'kappa_p<0 pairs checked',n,'all assertions passed; shapes (a,b):',dict(sorted(shapes.items())))
