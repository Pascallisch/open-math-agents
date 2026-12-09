"""ALT1 bounded pilot: b, smaller prime p in (floor(s/D), floor(s/D)+X], a in [2,AMAX], all c>=2 (exact cutoff)."""
import sys, json, time
sys.path.insert(0,'../p27')
from gmpy2 import mpz, next_prime
from alt1 import roots_c
from core1 import A_of
b,X,AMAX,out=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
A,s,D=A_of(b); T=s//D; t0=time.time()
p=next_prime(T); n=0; hits=[]; cmax_used=0; bad=[]
while p<=T+X:
    for a in range(2,AMAX+1):
        h,c,st=roots_c(A,s,D,p,a)
        hits+=h; cmax_used=max(cmax_used,c)
        if st!='cut': bad.append((int(p),a,st))
    n+=1; p=next_prime(p)
rec=dict(b=b,p_interval=f'({int(T)},{int(T+X)}]',primes=n,a_range=[2,AMAX],c='all>=2 (exact cutoff)',max_c_reached=cmax_used,
         not_cut=bad[:20],n_not_cut=len(bad),hits=hits,sec=round(time.time()-t0,1))
open(out,'a').write(json.dumps(rec)+'\n'); print(json.dumps(rec))
