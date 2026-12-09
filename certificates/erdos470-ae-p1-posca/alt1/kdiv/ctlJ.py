"""Controls: brute-force toy solutions (ctlK family, general d). For each toy (q,R): role-1 box [q,q] x [R,R]-bounds and
role-2 analogue: T must NOT exclude; j-scan with J = Jbound must find it; must-fail: j-scan with J = j_true-1 misses it
(when j_true>1); direct scan over [q-3,q+3] finds it."""
import sys; sys.path.insert(0,'.')
from lemJ import *
from sympy import divisor_sigma, primerange
n=f1=f2=fd=noT=mf1=mf1n=mf2=mf2n=0
for A in range(1,4001,2):
    s=int(divisor_sigma(A)); D=2*A-s
    if D<=0: continue
    ps=[x for x in primerange(3,400) if A%x]
    for p in ps:
      if D*p<=2*A: continue
      for r in ps:
        if r<=p: continue
        for a in range(2,5):
          for c in range(2,5):
            d=2*A*p**a*r**c - s*S(p,a)*S(r,c)
            if not (0<d<min(E(D,s,p,a),E(D,s,r,c))): continue
            n+=1; L=lambda x: D*x-2*A
            lo,hi=max(p-5,(2*A)//D+1),p+5
            while E(D,s,lo,a)<=0: lo+=1
            J1=Jbound(A,s,D,a,c,d,lo,r+10); j1=(2*A*s*S(r,c-1)-d*L(p))//E(D,s,p,a)
            assert (2*A*s*S(r,c-1)-d*L(p))%E(D,s,p,a)==0
            noT+= 1<=j1<=J1
            f1+= (p,r) in jscan(A,s,D,a,c,d,lo,hi,min(J1,j1+50),1,a,c,jlo=max(1,j1-50))[0]
            if j1>1: mf1n+=1; mf1+= (p,r) not in jscan(A,s,D,a,c,d,lo,hi,j1-1,1,a,c,jlo=max(1,j1-50))[0]
            rl,rh=max(r-5,(2*A)//D+1),r+5
            while E(D,s,rl,c)<=0: rl+=1
            J2=Jbound(A,s,D,c,a,d,rl,p+10); j2=(2*A*s*S(p,a-1)-d*L(r))//E(D,s,r,c)
            noT2=1<=j2<=J2; f2+= noT2 and (p,r) in jscan(A,s,D,c,a,d,rl,rh,min(J2,j2+50),2,a,c,jlo=max(1,j2-50))[0]
            if j2>1: mf2n+=1; mf2+= (p,r) not in jscan(A,s,D,c,a,d,rl,rh,j2-1,2,a,c,jlo=max(1,j2-50))[0]
            fd+= (p,r) in direct(A,s,D,a,c,d,lo,hi)[0]
print('toys',n,'| 1<=j_true<=J (role1)',noT,'| role1 j-scan found',f1,'| role2 j-scan found',f2,'| direct found',fd)
print('must-fail j<j_true: role1 missed',mf1,'/',mf1n,' role2 missed',mf2,'/',mf2n)
