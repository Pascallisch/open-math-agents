"""AE-P28-R complete per-(b,a) cover via the K-reduction + certified Howgrave-Graham (hg2.py).
For any solution (p,a,r) of 2A p^a r - s sigma(p^a)(r+1) = 6 with p>5, F!=6 (t>=1):
  t*E(p) = N0 - 6Dp, E(p)=D p^a - s sigma(p^{a-1}) >0, and E(p) | K_{b,a}.
  E1 := E with primes of 6*g1 removed (g1=gcd(D,s(s+6))): gcd(E1,6D)=1, E1 | K1 (K stripped of 6D-primes),
  E1 | 6Dp - N0, and E1 >= E/Kbad (Kbad = 6g1-smooth part of K).
  Lemma: any prime q | gcd(E,D) divides tE = N0-6Dp == s(s+6) (mod D), so q | g1.
  For p>2A/D: E(p) > p^{a-1} j(p), j=Dp-2A; and t>=1 => p^{a-1} j(p) < N0  (p_max).
Cover: B1 candidate p=ceil(2A/D)-1 and p in [ceil(2A/D), p_max]: exact test on the first W0 integers,
then certified HG intervals [lo,hi] with B = lo^{a-1} j(lo) // Kbad (every p in [lo,hi] with
gcd(6Dp-N0,K1) >= B is a root of the certified polynomial). Each candidate is tested exactly."""
import sys, json, time
sys.path.insert(0,'../p27')
from gmpy2 import mpz, gcd, is_prime
from hg2 import hg_interval
from p28r_K import Kba
from core1 import A_of
def sig(p,a): return (p**(a+1)-1)//(p-1)
def strip(n,m):
    good=n; bad=mpz(1)
    while True:
        g=gcd(good,m)
        if g==1: return bad,good
        good//=g; bad*=g
def exact(A,s,D,a,p):
    if p<2: return None
    E=D*p**a-s*sig(p,a-1)
    if E<=0: return None
    num=2*A*p**a+6
    if num%E: return None
    r=num//E-1
    return dict(p=int(p),a=a,r=int(r),p_prime=bool(is_prime(p)),r_prime=bool(is_prime(r)),distinct=bool(p!=r))
def cover(b,a,W0=10**5,plant=None,A_s_D=None):
    A,s,D=A_s_D if A_s_D else A_of(b)
    K,N0=Kba(A,s,D,a)
    if plant is not None: K=plant
    g1=gcd(D,s*(s+6)); Kbad,_=strip(K,6*g1); _,K1=strip(K,6*D)
    assert gcd(K1,6*D)==1
    pc=-(-2*A//D)
    if pc**(a-1)*(D*pc-2*A)>=N0:
        e=exact(A,s,D,a,mpz(pc-1))
        return dict(b=b,a=a,p_range='empty: pc^(a-1) j(pc) >= N0',B1=bool(e),solutions=[e] if e else [],sec=0.0)
    lo,hi=pc,pc+1
    while hi**(a-1)*(D*hi-2*A)<N0: hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if m**(a-1)*(D*m-2*A)<N0: lo=m
        else: hi=m
    pmax=lo
    sols=[]; gcdhits=[]; t0=time.time()
    for p in [pc-1]+list(range(int(pc),int(min(pmax,pc+W0-1))+1)):
        e=exact(A,s,D,a,mpz(p))
        if e: sols.append(e)
    lo=pc+W0; w=mpz(10**6); ivs=0; m,tt=2,2; ms=[]; maxdim=0; cands=0
    while lo<=pmax:
        hi=min(pmax,lo+w-1)
        B=(lo**(a-1)*(D*lo-2*A))//Kbad
        import math
        beta=math.log(int(B))/math.log(int(K1)) if B>1 else 0.01
        tt=max(1,round(m*(1/beta-1)))
        _t=time.time(); res,info=hg_interval(K1,6*D,N0,int(lo),int(hi),int(B),m,tt)
        print('IV',b,a,'lo-pc=%.3e'%float(lo-pc),'w=%.2e'%float(w),'m',m,'t',tt,'beta %.3f'%beta,'ok',res is not None,'%.1fs'%(time.time()-_t),file=sys.stderr,flush=True)
        if res is None:
            if m<8: m+=1; continue
            w//=2; m=4
            if w<10**3: raise RuntimeError(f'cannot certify at lo={lo}')
            continue
        maxdim=max(maxdim,info['n']); ivs+=1; ms.append(m)
        if m>3: m-=1
        for p in res:
            cands+=1
            if gcd(6*D*p-N0,K1)>=B:
                gcdhits.append(int(p))
                e=exact(A,s,D,a,mpz(p))
                if e: sols.append(e)
        lo=hi+1; w*=4
    return dict(b=b,a=a,p_range=[int(pc-1),int(pmax)],brute=int(W0),hg_intervals=ivs,max_dim=maxdim,candidates=cands,
                gcd_hits=gcdhits,K_digits=len(str(K)),K1_digits=len(str(K1)),Kbad=int(Kbad),solutions=sols,sec=round(time.time()-t0,1))
if __name__=='__main__':
    b=int(sys.argv[1]); a=int(sys.argv[2]); out=sys.argv[3]
    while True:
        r=cover(b,a); print(json.dumps(r),flush=True); open(out,'a').write(json.dumps(r)+'\n')
        if isinstance(r['p_range'],str): break      # empty for this a, hence for all larger a (p^(a-1) j increasing in a)
        a+=1
