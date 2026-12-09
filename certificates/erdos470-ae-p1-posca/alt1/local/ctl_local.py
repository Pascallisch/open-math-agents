"""Planted: toy cores with brute-force solutions (ctlK family) must be locally solvable mod every tested m (q,R units mod m
when gcd(qR,m)=1; we test only m coprime to the planted q,R). Must-fail: for the real core, find constants d' that ARE obstructed
mod some small m and check the routine reports them (and that d=6 is not among them at those m)."""
import sys; sys.path.insert(0,'.'); sys.path.insert(0,'../replay')
from localsolv import *
from sympy import divisor_sigma, primerange
sig=lambda p,e:(p**(e+1)-1)//(p-1)
n=bad=0
for A in range(1,301,2):
    s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    ps=[x for x in primerange(3,120) if A%x]
    for p in ps:
      if D*p<=2*A: continue
      for r in ps:
        if r<=p: continue
        for a in range(2,4):
          for c in range(2,4):
            d=2*A*p**a*r**c-s*sig(p,a)*sig(r,c)
            if not (0<d): continue
            for m in [3,4,5,7,8,9,11,13]:
                if gcd(p*r,m)!=1: continue
                n+=1; bad+= counts(A%m,s%m,d%m,a,c,m)[0]==0
print('planted toy (A,p,r,a,c,d) x moduli: obstructed',bad,'/',n,'(must be 0)')
import replay_b1 as R
hits=[]
for m in [3,5,7,8,9,11,13,16,25,27]:
    for dd in range(m):
        if counts(R.A%m,R.s%m,dd,2,2,m)[0]==0: hits.append((m,dd))
print('must-fail: (m, d mod m) obstructed for the real core, pair (2,2):',hits[:20],'| d=6 obstructed at those m?',[ (m,dd) for m,dd in hits if dd==6%m])
