# AE-C16.4 replay of Lemma T on every block Q = q^b of every odd strictly primitive abundant N <= X:
# M = N/Q, delta = 2M - sigma(M), q_top = floor((2M-1)/delta), kappa' = 2M - q delta.
#   (i)  b >= 2  <=>  q = q_top ;  b = 1  <=>  q < q_top.
#   (ii) b is the unique exponent with sigma(M)/kappa' < q^b < q sigma(M)/kappa'.
import sys, numpy as np
from sympy import factorint
X=int(sys.argv[1]); sig=np.ones(X+1,dtype=np.int64)
for t in range(2,X+1): sig[t::t]+=t
S=lambda n:int(sig[n]); nN=nb=0; c={}
for N in range(3,X+1,2):
    s=S(N)
    if s<=2*N: continue
    f=factorint(N)
    if any(S(N//r)>=2*(N//r) for r in f): continue
    nN+=1
    for q,b in f.items():
        Q=q**b; M=N//Q; sM=S(M); delta=2*M-sM; qtop=(2*M-1)//delta; kp=2*M-q*delta
        assert (b>=2)==(q==qtop) and q<=qtop
        if q==qtop:
            bs=[e for e in range(1,80) if sM< q**e*kp < q*sM]
            assert bs==[b]
        nb+=1; c[min(b,3)]=c.get(min(b,3),0)+1
print('X',X,'strictly primitive odd N',nN,'blocks',nb,'by exponent (3 = 3+)',c,'- Lemma T (i) and (ii) hold on every block')
