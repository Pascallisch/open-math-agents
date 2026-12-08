import sys,json,time
sys.path.insert(0,'../p27')
from gmpy2 import mpz,next_prime,is_prime
from p28 import solve_P,solve_R,regimeII,A_of,PSTAR
from holes import bad_b
b=int(sys.argv[1]); X=int(sys.argv[2]); out=sys.argv[3]
A,s,D=A_of(b)
p0=2*A//D; rlo=s//D
rec=dict(b=b,X=X,p0_floor=int(p0),sD_floor=int(rlo),pstar=int(PSTAR),admissible=not bad_b(b))
t=time.time()
pp,II=regimeII(A,s,D,400); rec['regimeII_p']=pp; rec['regimeII']=II
hits=[];n=0;amaxP=0
p=next_prime(p0)   # j=Dp-2A>0 iff p>2A/D
while p<=p0+X:
    h,ac=solve_P(A,s,D,p); hits+=h; n+=1; amaxP=max(amaxP,ac); p=next_prime(p)
rec['P_interval']=f'({int(p0)},{int(p0+X)}]'; rec['P_primes']=n; rec['P_a_cut_max']=amaxP; rec['P_hits']=hits
hits=[];n=0;amaxR=0
r=next_prime(rlo)
while r<=rlo+X:
    h,ac,_=solve_R(A,s,D,r); hits+=h; n+=1; amaxR=max(amaxR,ac); r=next_prime(r)
rec['R_interval']=f'({int(rlo)},{int(rlo+X)}]'; rec['R_primes']=n; rec['R_a_stop_max']=amaxR; rec['R_hits']=hits
rec['sec']=round(time.time()-t,1)
open(out,'a').write(json.dumps(rec)+'\n'); print(json.dumps(rec))
