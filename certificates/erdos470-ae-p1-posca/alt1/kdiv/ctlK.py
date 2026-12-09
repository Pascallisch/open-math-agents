"""Soundness of Lemma K on brute-force small-d toy solutions (same family as lemT_ctl2: odd A<=4000, p,r<400, a,c<=4, 0<d<min(Ea,Ec)).
q := smaller prime (exponent es), R larger (eb).  Check: k = q s - L(q)(R-1) > 0 ; L(q) | 2As - D k ; k < L(q)/sigma(R^{eb-1}) + 2As/(L(q) q^{es-1})."""
import sys; sys.path.insert(0,'..'); sys.path.insert(0,'../../p27')
from sympy import divisor_sigma, primerange
from fractions import Fraction as Fr
from alt1 import S,E
n=ok=0
for A in range(1,4001,2):
    s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    ps=[q for q in primerange(3,400) if A%q]
    for p in ps:
      if D*p<=2*A: continue
      for r in ps:
        if r<=p or D*r<=2*A: continue
        for a in range(2,5):
          for c in range(2,5):
            for (q,es,R,eb) in [(p,a,r,c)]:
              d=2*A*q**es*R**eb - s*S(q,es)*S(R,eb)
              if not (0<d<min(E(D,s,q,es),E(D,s,R,eb))): continue
              n+=1; L=D*q-2*A; k=q*s-L*(R-1)
              ok+= k>0 and (2*A*s-D*k)%L==0 and Fr(k) < Fr(L,S(R,eb-1)) + Fr(2*A*s, L*q**(es-1))
print('Lemma K soundness on small-d toy solutions:',ok,'/',n)
