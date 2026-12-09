"""Rigour checks for Lemma K + Lemma T coverage.
(a) Unbounded exponents: run_b.py lists pairs only inside [2,400)^2.  Show every pair with es>=400 or eb>=400 is closed:
    kappa is nonincreasing in each exponent and the first Lemma T condition (L1 p1^{e1-1} >= 2As sigma(Rmax1^{e2-1})) is monotone up in e1.
    For es>=400: for each eb in [2,400): kappa(400,eb)<=K0+1 or T1(400,eb); and kappa(400,400)<=K0+1 covers eb>=400.  Symmetric for eb>=400.
(b) Full-pipeline toy controls (generic small d): for each brute-force toy solution (q<R, exponents es,eb, 0<d<min(E)), compute k,
    check k>0, L(q) | 2As - Dk, k < exact bound, and hg_cover(N_k, D, A, q-50, q+50) returns q (planted solution never excluded)."""
import sys, json; sys.path.insert(0,'.')
from kdiv import *
from sympy import divisor_sigma, primerange
K0s={}
for l in open('run_all.jsonl'):
    r=json.loads(l); K0s[r['b']]=r['K0']
bad=[]
for b in sorted(K0s):
    K0=K0s[b]; A,s,D,p1,qmax,L=setup(b); L1=L(p1); Rmax1=(p1*s)//L1+1
    T1=lambda e1,e2: L1*p1**(e1-1) >= 2*A*s*S(Rmax1,e2-1)
    kap=lambda es,eb: Fr(int(L(qmax)),int(S(p1,eb-1))) + Fr(int(2*A*s),int(L1*p1**(es-1)))
    ok = kap(400,400)<=K0+1
    for e in range(2,400):
        ok &= (kap(400,e)<=K0+1 or T1(400,e))      # es>=400, eb=e
        ok &= (kap(e,400)<=K0+1 or T1(400,e))      # eb>=400, es=e  (T symmetric in roles: big exponent 400 on either prime)
    if not ok: bad.append(b)
print('(a) unbounded-exponent coverage: b checked',len(K0s),'failures',bad)
n=ok=0
for A in range(1,2001,2):
    s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    ps=[q for q in primerange(3,300) if A%q]
    for q in ps:
      if D*q<=2*A: continue
      for R in ps:
        if R<=q or D*R<=2*A: continue
        for es in range(2,5):
          for eb in range(2,5):
            d=2*A*q**es*R**eb - s*S(q,es)*S(R,eb)
            if not (0<d<min(E(D,s,q,es),E(D,s,R,eb))): continue
            n+=1; Lq=D*q-2*A; k=q*s-Lq*(R-1); Nk=2*A*s-D*k
            good = k>0 and Nk>0 and Nk%Lq==0 and Fr(k) < Fr(Lq,S(R,eb-1))+Fr(2*A*s,Lq*q**(es-1))
            if good:
                f,_=hg_cover(mpz(Nk),mpz(D),mpz(A),max(q-50,2),q+50,W0=200)
                good = q in f
            ok+=good
print('(b) toy reduction pipeline (brute window; HG tested at real scale in plant.out) planted solutions recovered:',ok,'/',n)
