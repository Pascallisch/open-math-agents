import sys,json,time
sys.path.insert(0,'../p27')
from gmpy2 import next_prime
from p28 import solve_P,A_of
b=int(sys.argv[1]); lo=int(sys.argv[2]); hi=int(sys.argv[3]); out=sys.argv[4]
A,s,D=A_of(b); p0=2*A//D; t=time.time()
p=next_prime(p0+lo); n=0; hits=[]
while p<=p0+hi:
    h,_=solve_P(A,s,D,p); hits+=h; n+=1; p=next_prime(p)
rec=dict(b=b,branch='P',interval=f'({int(p0+lo)},{int(p0+hi)}]',offsets=[lo,hi],primes=n,hits=hits,sec=round(time.time()-t,1))
open(out,'a').write(json.dumps(rec)+'\n'); print(json.dumps(rec))
