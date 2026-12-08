# AE-C16.4 replay of the top-prime rigidity lemma on every ordered pair (P, Q) of blocks of every odd strictly
# primitive abundant N <= X:  delta = 2PR - sigma(PR) >= 1, q_top = floor((2PR-1)/delta), j = q_top - q >= 0;
# lemma: b >= 2 => j <= 1;  b >= 3 => j = 0.  Also checks kappa' = 2PR - q delta = 1 + (2PR-1) mod delta + j delta,
# Q kappa' = E(q-1) + sigma(PR), and E <= sigma(PR) - q.
import sys, numpy as np
from sympy import factorint
X=int(sys.argv[1]); sig=np.ones(X+1,dtype=np.int64)
for t in range(2,X+1): sig[t::t]+=t
S=lambda n:int(sig[n]); cnt={}; nN=0
for N in range(3,X+1,2):
    s=S(N)
    if s<=2*N: continue
    f=factorint(N)
    if any(S(N//r)>=2*(N//r) for r in f): continue
    nN+=1; E=s-2*N
    for p in f:
        for q in f:
            if p==q: continue
            P=p**f[p]; Q=q**f[q]; b=f[q]; PR=N//Q; sPR=S(PR); delta=2*PR-sPR
            assert delta>=1
            qtop=(2*PR-1)//delta; j=qtop-q; kp=2*PR-q*delta
            assert j>=0 and kp>=1 and Q*kp==E*(q-1)+sPR and E<=sPR-q
            if b>=2: assert j<=1
            if b>=3: assert j==0
            key=(min(b,3),j if j<2 else '2+'); cnt[key]=cnt.get(key,0)+1
print('X',X,'strictly primitive odd N',nN,'all assertions passed; (b capped at 3, j) counts:',dict(sorted(cnt.items(),key=str)))
