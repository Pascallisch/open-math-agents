"""Small-d planted controls for Lemma T: brute-force toy odd cores A (deficient), fresh primes p != r (coprime to A), a,c in [2,4],
with 0 < d := 2A p^a r^c - sigma(A)sigma(p^a)sigma(r^c) < min(E_a(p), E_c(r))  (the regime Lemma T uses: m >= 1 both ways).
For each: check the Rmax step, the S3 step (when 2As*u - dL > 0), L>0, and that the d-version criterion with q1=min(p,r) does NOT exclude (a,c)."""
import sys; sys.path.insert(0,'../p27')
from sympy import divisor_sigma, primerange, gcd
from alt1 import S,E
def crit(A,s,D,q1,a,c):
    L1=D*q1-2*A
    if L1<=0: return False
    Rm=(q1*s)//L1+1
    if not (D*Rm-2*A < A*s//3): return False
    return L1*q1**(a-1) >= 2*A*s*S(Rm,c-1)
n=ok=0; ex=[]
for A in range(1,4001,2):
    s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    ps=[q for q in primerange(3,400) if A%q]
    for p in ps:
      if D*p<=2*A: continue
      for r in ps:
        if r==p or D*r<=2*A: continue
        for a in range(2,5):
          Ea=E(D,s,p,a)
          for c in range(2,5):
            d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
            Ec=E(D,s,r,c)
            if not (0<d<min(Ea,Ec)): continue
            n+=1; good=True
            for (P,aa,R,cc) in [(p,a,r,c),(r,c,p,a)]:
                L=D*P-2*A; EP=E(D,s,P,aa); u=S(R,cc-1)
                good &= L>0 and (R-1)*L < P*s
                if 2*A*s*u-d*L>0: good &= EP <= 2*A*s*u-d*L
                good &= not crit(A,s,D,min(p,r),aa,cc)
            ok+=good
            if len(ex)<3: ex.append((A,p,a,r,c,d))
print('small-d planted toy solutions:',n,' all steps sound, pair not excluded:',ok,' examples (A,p,a,r,c,d):',ex)
