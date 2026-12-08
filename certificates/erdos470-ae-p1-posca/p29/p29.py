"""AE-P29: P = H_b * p * r * q, three fresh singletons p<r<q, sigma(P) = 2P - 6.
Identity: with A=H_b, s=sigma(A), D=2A-s:   D*p*r*q - s*(pr+pq+rq+p+r+q+1) = 6.
Last-prime identity: q = (s(p+1)(r+1)+6) / ((Dp-s) r - s(p+1)) .
Per-p two-prime form (P27 core2 with A'=Ap, s'=s(p+1), D'=Dp-s):
   (D' r - s')(D' q - s') = K'(p) = 2Ap*s(p+1) + 6 D'.
Ordering bounds: s/D < p < 3s/D + 3 ;  s'/D' < r < 2s'/D' + 2 (given p).
N1: every new singleton is 1 mod 3.
This file: first surviving configuration = smallest admissible p for b=1, solved completely for (r,q)
with certified HG (P16 hg.py) exactly as P27 core2."""
import sys, json, time
sys.path.insert(0,'../p27'); sys.path.insert(0,'../p16')
from gmpy2 import mpz, isqrt, gcd, is_prime, next_prime
from hg import hg_interval
from core1 import A_of
def solve2(A1,s1,brute=10**6):
    D0=2*A1-s1; K0=2*A1*s1+6*D0
    c=gcd(s1,D0); assert K0%c==0
    D=D0//c; s=s1//c; K=K0//c
    if gcd(D,K)!=1: return dict(error='gcd(D,K)!=1',c=int(c))
    sq=isqrt(K0)//c
    plo=s//D+1; phi=(s+sq)//D
    hits=[]; t0=time.time()
    for p in range(int(plo),int(min(phi,plo+brute))+1):
        if K%(D*p-s)==0: hits.append(int(p))
    lo=plo+brute+1; w=10**6; ivs=0; m=2; tt=2
    while lo<=phi:
        hi=min(phi,lo+w-1); B=D*lo-s
        res,info=hg_interval(K,D,s,int(lo),int(hi),int(B),m,tt)
        if res is None:
            if w>10**6: w//=2; continue
            m+=1; tt+=1; continue
        hits+=res; ivs+=1; lo=hi+1; w*=2
    sols=[]
    for p1 in hits:
        xx=c*(D*p1-s); y=K0//xx
        if (y+s*c)%D0==0:
            p2=(y+s*c)//D0; sols.append(dict(r=int(p1),q=int(p2),r_prime=bool(is_prime(p1)),q_prime=bool(is_prime(p2))))
    return dict(c=int(c),r_range=[int(plo),int(phi)],n_intervals=ivs,final_m=m,divisor_hits=len(hits),solutions=sols,sec=round(time.time()-t0,1))
if __name__=='__main__':
    b=int(sys.argv[1]); n=int(sys.argv[2]); out=sys.argv[3]
    A,s,D=A_of(b)
    p=next_prime(s//D); done=0
    print('b',b,'s/D=',int(s//D),'p upper bound 3s/D+3=',int(3*s//D+3))
    while done<n:
        if p%3==1:
            A1=A*p; s1=s*(p+1)
            r=solve2(A1,s1); r.update(b=b,p=int(p),Dprime=int(D*p-s))
            print(json.dumps(r),flush=True); open(out,'a').write(json.dumps(r)+'\n'); done+=1
        p=next_prime(p)
