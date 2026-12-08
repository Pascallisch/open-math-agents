"""d=6 core P=V x^b p1 p2 (two fresh singleton primes): (D p1 - s)(D p2 - s) = K = 2A s + 6D.
Find every divisor x = D p1 - s of K with 0 < x <= sqrt(K): brute force small p1-offset, then
certified Howgrave-Graham intervals (P16 hg.py). Appends one JSON line per b to core2.jsonl."""
import sys, json, time
sys.path.insert(0,'/workspace/erdos470-grok-scratch/p16')
from hg import hg_interval
from gmpy2 import mpz, isqrt, gcd, is_prime
from core1 import A_of
def solve(b, brute=10**6, plant=None):
    A,s,D0=A_of(b); K0=2*A*s+6*D0
    if plant: K0=(D0*plant[0]-s)*(D0*plant[1]-s)
    c=gcd(s,D0); assert K0%c==0
    D=D0//c; s=s//c; K=K0//c          # x1=(D0 p1 - s0)/c divides K0/c
    assert gcd(D,K)==1
    sq=isqrt(K0)//c                   # x=c*x1 <= sqrt(K0)
    plo=s//D+1; phi=(s+sq)//D
    hits=[]; t0=time.time()
    for p in range(int(plo),int(min(phi,plo+brute))+1):
        xx=D*p-s
        if K%xx==0: hits.append(int(p))
    lo=plo+brute+1; w=10**6; ivs=0; m=2; tt=2
    while lo<=phi:
        hi=min(phi,lo+w-1)
        B=D*lo-s
        res,info=hg_interval(K,D,s,int(lo),int(hi),int(B),m,tt)
        if res is None:
            if w>10**6: w//=2; continue
            m+=1; tt+=1; continue
        hits+=res; ivs+=1; lo=hi+1; w*=2
    sols=[]
    for p1 in hits:
        xx=c*(D*p1-s); y=K0//xx       # y = D0 p2 - s0
        if (y+s*c)%(D0)==0:
            p2=(y+s*c)//D0
            sols.append(dict(p1=int(p1),p2=int(p2),prime1=bool(is_prime(p1)),prime2=bool(is_prime(p2))))
    return dict(b=b,c=int(c),p1_range=[int(plo),int(phi)],n_intervals=ivs,final_m=m,divisor_hits=len(hits),solutions=sols,sec=round(time.time()-t0,1))
if __name__=='__main__':
    for b in range(int(sys.argv[1]),int(sys.argv[2])+1):
        r=solve(b); print(json.dumps(r),flush=True)
        open('core2.jsonl','a').write(json.dumps(r)+'\n')
