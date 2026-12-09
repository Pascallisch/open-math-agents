import sys, json, time; sys.path.insert(0,'.')
from kdiv import *
b=int(sys.argv[1]); K0=int(sys.argv[2])
A,s,D,p1,qmax,L=setup(b)
t0=time.time(); cands=[]; sols=[]; maxdim=0
for k in range(1,K0+1):
    Nk=2*A*s-D*k; assert Nk>0
    f,info=hg_cover(Nk,D,A,p1,qmax)
    maxdim=max(maxdim,info['max_dim'])
    for q in f:
        cands.append((k,int(q)))
        sols+=full_test(A,s,D,q,k,range(2,201))
# exponent pairs left: kappa > K0+1 and not excluded by Lemma T (either role)
L1=L(p1); Rmax1=(p1*s)//L1+1
def T_excl(e1,e2): return L1*p1**(e1-1) >= 2*A*s*S(Rmax1,e2-1) or L1*p1**(e2-1) >= 2*A*s*S(Rmax1,e1-1)
left=[]
EMAX=400
for es in range(2,EMAX):
    for eb in range(2,EMAX):
        if T_excl(es,eb): continue
        if kappa(b,es,eb) <= K0+1: continue
        left.append((es,eb))
# sanity: no pair near EMAX left (so EMAX is large enough): kappa decreasing in both, T excludes far from diagonal
assert all(es<EMAX-50 and eb<EMAX-50 for es,eb in left)
rec=dict(b=b,K0=K0,q_range=[int(p1),int(qmax)],hg_max_dim=maxdim,divisor_candidates=cands,solutions=sols,
         pairs_left_small_prime_exp_es_big_eb=left,n_left=len(left),sec=round(time.time()-t0,1))
print(json.dumps(rec))
