"""Soundness controls for Lemma T (generic d): for planted solutions (A,s,p,a,r,c,d>0), with q1 := min(p,r) playing p1:
  (i)  r-1 < p s / L(p)  and  p-1 < r s / L(r)   (the Rmax step)
  (ii) if 2As*u - dL > 0 then Ea <= 2As*u - dL   (the S3 step), where u = sigma(r^{c-1})
  (iii) the Lemma T criterion (d-version: L(q1) q1^(a-1) >= 2As*sigma(Rmax(q1)^(c-1)), applied when D*Rmax-2A < As/3)
       must NOT exclude the planted (a,c) — and likewise for the swapped roles.
Also a negative control: the criterion DOES exclude fake large-a pairs at the same core (shows it is not vacuous)."""
import sys, random; sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime
from alt1 import S,E
from core1 import A_of
random.seed(4703); n=0; ok=0; nontriv=0
def crit(A,s,D,q1,a,c):
    L1=D*q1-2*A; Rm=(q1*s)//L1+1
    if not (D*Rm-2*A < A*s//3): return False
    return L1*q1**(a-1) >= 2*A*s*S(Rm,c-1)
cores=[]
for _ in range(60):
    A=mpz(random.randrange(10**30,10**31))|1; D=A//random.randint(10**5,10**7); cores.append((A,2*A-D,D))
cores.append(A_of(1)); cores.append(A_of(4))
for (A,s,D) in cores:
    T=s//D
    for _ in range(8):
        p=next_prime(2*T+random.randint(2,T//8)); r=next_prime(2*T+random.randint(2,T//4))
        if p==r: continue
        a,c=random.randint(2,7),random.randint(2,7)
        d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
        if d<=0: continue
        n+=1; good=True
        for (P,aa,R,cc) in [(p,a,r,c),(r,c,p,a)]:
            L=D*P-2*A; Ea=E(D,s,P,aa); u=S(R,cc-1)
            good &= (R-1)*L < P*s
            if 2*A*s*u-d*L>0: good &= Ea <= 2*A*s*u-d*L
            good &= not crit(A,s,D,min(p,r),aa,cc)
        ok+=good
        nontriv+= crit(A,s,D,min(p,r),a+40,c)
print('planted generic-d solutions:',n,' all Lemma T steps sound & planted pair not excluded:',ok,' criterion excludes fake (a+40,c):',nontriv)
