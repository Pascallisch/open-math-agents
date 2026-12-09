"""Planted: toy cores with exact solutions of 2A p^a r^c - σ(A)σ(p^a)σ(r^c) = d (d>0), run through scan.obstructed with
moduli coprime to p*r (both G and S paths, using factorint(A)); must never be obstructed. Must-fail: real b=1 (2,2) must be
obstructed; real b=3 (2,3) via m=5; and a wrong constant d=7 must be obstructed for b=1 (2,3)."""
from scan import *
from sympy import divisor_sigma, primerange, factorint
n=bad=0
for A in range(1,241,2):
    s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    fac=list(factorint(A).items()); ps=[x for x in primerange(3,80) if A%x]
    for p in ps:
      for r in ps:
        if r<=p: continue
        for a in (2,3):
          for c in (2,3):
            dd=2*A*p**a*r**c-s*sig(p,a)*sig(r,c)
            if dd<=0: continue
            gen=[m for m in GEN[:30]+[4,8,9,25,27] if gcd(m,p*r)==1]
            n+=1; o=obstructed(A,s,a,c,fac,d=dd,gen=gen)
            if o:
                bad+=1
                if bad<5: print("PLANTED OBSTRUCTED",A,p,r,a,c,dd,o)
print('planted:',bad,'/',n,'obstructed (must be 0)')
A,s,D,fac=core(1); print('must-fail b1 (2,2):',obstructed(A,s,2,2,fac),' b1 (2,3) d=7:',obstructed(A,s,2,3,fac,d=7))
A,s,D,fac=core(3); print('must-fail b3 (2,3):',obstructed(A,s,2,3,fac),'(expect G 5)')
