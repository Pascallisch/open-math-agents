# AE-C16.5 replay on every odd strictly primitive abundant N <= X.
# Lemma U: for every block Q = q^b with b >= 2 and M = N/Q, delta = 2M - sigma(M), kappa' = 2M - q delta:
#     kappa' * sigma(M)^(b-2) < delta^(b-1),   and hence   Q^(b-1) < 2^b M^b.
# Two-block criterion: for every ordered pair of blocks P = p^a, Q = q^b with R = N/(PQ), d = 2R - sigma(R),
#   s = sigma(p^(a-1)), t = sigma(q^(b-1)), X = 2R(p+q-1) - d p q, kappa_p = 2R - p d, kappa_q = 2R - q d,
#   delta_P = d - kappa_p s, delta_Q = d - kappa_q t, kappa' = 2PR - q delta_P, kappa'' = 2QR - p delta_Q:
#   kappa' = kappa_q + s X,  kappa'' = kappa_p + t X,  E = t kappa' - delta_P = s kappa'' - delta_Q,
#   and t kappa' < 2PR, s kappa'' < 2QR (N/q and N/p deficient).
import sys, numpy as np
from sympy import factorint
X=int(sys.argv[1]); sig=np.ones(X+1,dtype=np.int64)
for t in range(2,X+1): sig[t::t]+=t
S=lambda n:int(sig[n]); nN=nb=npair=0; worst={}
gs=lambda r,e:(r**(e+1)-1)//(r-1)
for N in range(3,X+1,2):
    s=S(N)
    if s<=2*N: continue
    f=factorint(N)
    if any(S(N//r)>=2*(N//r) for r in f): continue
    nN+=1; E=s-2*N
    for q,b in f.items():
        if b<2: continue
        Q=q**b; M=N//Q; sM=S(M); de=2*M-sM; kp=2*M-q*de
        assert kp*sM**(b-2) < de**(b-1) and Q**(b-1) < 2**b*M**b
        nb+=1; r=kp*sM**(b-2)/de**(b-1); bb=min(b,4); worst[bb]=max(worst.get(bb,0),r)
    for p,a in f.items():
        for q,b in f.items():
            if p==q: continue
            P=p**a; Q=q**b; R=N//(P*Q); d=2*R-S(R); sp=gs(p,a-1); tq=gs(q,b-1)
            Xv=2*R*(p+q-1)-d*p*q; kp_=2*R-p*d; kq_=2*R-q*d; dP=d-kp_*sp; dQ=d-kq_*tq
            k1=2*P*R-q*dP; k2=2*Q*R-p*dQ
            assert dP==2*P*R-S(P*R) and dQ==2*Q*R-S(Q*R)
            assert k1==kq_+sp*Xv and k2==kp_+tq*Xv and E==tq*k1-dP==sp*k2-dQ
            assert tq*k1<2*P*R and sp*k2<2*Q*R and tq*k1>dP
            npair+=1
print('X',X,'strictly primitive odd N',nN,'blocks with b>=2',nb,'ordered block pairs',npair)
print('Lemma U holds on every block; max of kappa\'*sigma(M)^(b-2)/delta^(b-1) by b (4 = 4+):',{k:round(v,6) for k,v in sorted(worst.items())})
print('two-block identities and inequalities hold on every ordered pair')
