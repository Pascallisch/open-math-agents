import sys, random; sys.path.insert(0,'.')
from lemU import *
from sympy import divisor_sigma, primerange
from alt1 import E
random.seed(3); bad=0
for _ in range(20000):   # enum_u vs brute force, coprime and non-coprime moduli
    m=random.randrange(2,3000); a=random.randrange(0,m)*random.choice([1,1,2,4])%m
    U0=random.randrange(0,500); U1=U0+random.randrange(0,800); w1=random.randrange(1,m) if m>1 else 1; w2=random.randrange(w1,m)
    if w1>=m: continue
    if enum_u(a,m,U0,U1,w1,w2)!=[u for u in range(U0,U1+1) if w1<=(a*u)%m<=w2]: bad+=1
print('enum_u vs brute force: mismatches',bad,'/ 20000')
n=found=miss_ok=0
for A in range(1,4001,2):
    s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    ps=[q for q in primerange(3,400) if A%q]
    for p in ps:
      if D*p<=2*A: continue
      for r in ps:
        if r<=p: continue
        for a in range(2,5):
          for c in range(2,5):
            d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
            if not (0<d<min(E(D,s,p,a),E(D,s,r,c))): continue
            n+=1; lo=(2*A)//D+1; lo=max(lo,p); hi=p
            res=solve_box(A,s,D,a,c,d,0,lo,hi)
            found+= (p,r) in res['hits']
            L=D*p-2*A; k=p*s-L*(r-1); k2=r*s-(D*r-2*A)*(p-1)
            res2=solve_box(A,s,D,a,c,d,0,lo,hi,kmax_override=min(k,k2)-1)   # must-fail: window just below the true k
            miss_ok+= (p,r) not in res2['hits']
print('planted toy solutions found:',found,'/',n,'; must-fail (kmax=k-1) correctly missed:',miss_ok,'/',n)
