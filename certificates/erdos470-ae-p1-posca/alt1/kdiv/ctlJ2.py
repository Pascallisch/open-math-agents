import sys; sys.path.insert(0,'.')
from lemJ import *
from sympy import divisor_sigma, primerange
def interval(A,s,D,a,c,d,Plo,Phi,j):
    M=2*A*s; h=lambda P: Fr(j*E(D,s,P,a)+d*(D*P-2*A),M)
    def first(pred):
        lo,hi=Plo,Phi+1
        while lo<hi:
            mid=(lo+hi)//2
            if pred(mid): hi=mid
            else: lo=mid+1
        return lo
    return first(lambda P: h(P)>=sr(rho(s,D,P,a),c)), first(lambda P: h(P)>=sr(rho(s,D,P,a)+1,c))
n=in1=in2=br=0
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
            j1=(2*A*s*S(r,c-1)-d*L(p))//E(D,s,p,a); j2=(2*A*s*S(p,a-1)-d*L(r))//E(D,s,r,c)
            lo=max(p-5,(2*A)//D+1)
            while E(D,s,lo,a)<=0: lo+=1
            Pa,Pb=interval(A,s,D,a,c,d,lo,p+5,j1); in1+= Pa<=p<Pb
            rl=max(r-5,(2*A)//D+1)
            while E(D,s,rl,c)<=0: rl+=1
            Pa,Pb=interval(A,s,D,c,a,d,rl,r+5,j2); in2+= Pa<=r<Pb
            rr=rho(s,D,p,a); br+= not test(A,s,D,a,c,d,p,rr.numerator//rr.denominator)   # broken: floor instead of ceil
print('toys',n,'| q in I(j_true) role1',in1,'| R in I(j_true) role2',in2,'| broken floor-reconstruction misses',br)
