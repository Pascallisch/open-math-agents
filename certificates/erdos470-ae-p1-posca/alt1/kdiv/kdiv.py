"""Lemma K (exact). Solution P = H_b q^{es} R^{eb}, q < R fresh primes, q the smaller (q in [p1, qmax], qmax = 2s/D+2), es,eb >= 2.
Apply Lemma S with p := q (exponent es), r := R (exponent eb):  k = q s - L(q)(R-1) > 0,  m = (E_es(q)-6)/sigma(R^{eb-1}) >= 1,
   k = (L m + 2As)/E_es(q)  <  L(q)/sigma(R^{eb-1}) + 2As/(L(q) q^{es-1})  <=  L(qmax)/sigma(p1^{eb-1}) + 2As/(L(p1) p1^{es-1}) =: kappa(es,eb).
Divisibility:  D(qs - k) = sL + 2As - Dk  and  L | qs - k   =>   L(q) | N_k := 2As - D k   (N_k > 0 for k < 2As/D).
So if kappa(es,eb) <= K0+1, every solution has k in [1,K0] and L(q) = Dq - 2A is a divisor of one of the fixed integers N_1..N_K0.
Certified HG (hg2.hg_interval, the P28-R tool) finds every q in [p1,qmax] with L(q) | N_k: reduce g1 = gcd(D,2A): L = g1 (D'q - A'),
x' = D'q - A' coprime to D', x' | N'' := (N_k/g1 stripped of primes shared with D').  Candidates are tested exactly (L | N_k, then R, primality, sigma)."""
import sys, json, time, math; sys.path.insert(0,'../../p27'); sys.path.insert(0,'../../p28'); sys.path.insert(0,'..')
from gmpy2 import mpz, next_prime, is_prime, gcd
from fractions import Fraction as Fr
from core1 import A_of
from alt1 import S,E
from hg2 import hg_interval
def strip(n,m):
    good=mpz(n)
    while True:
        g=gcd(good,m)
        if g==1: return good
        good//=g
def setup(b):
    A,s,D=A_of(b); p1=next_prime(s//D); qmax=2*s//D+2
    L=lambda q: D*q-2*A
    return A,s,D,p1,qmax,L
def kappa(b,es,eb):
    A,s,D,p1,qmax,L=setup(b)
    return Fr(int(L(qmax)),int(S(p1,eb-1))) + Fr(int(2*A*s),int(L(p1)*p1**(es-1)))
def hg_cover(N,D,A,lo_q,hi_q,W0=2000,log=None):
    """all q in [lo_q,hi_q] with (Dq-2A) | N  (certified), returns list of q."""
    g1=gcd(D,2*A); Dp=D//g1; Ap=2*A//g1
    if N%g1: return []
    N2=strip(N//g1, Dp)
    assert gcd(N2,Dp)==1
    found=[]
    q=lo_q
    for q in range(int(lo_q),int(min(hi_q,lo_q+W0-1))+1):
        if N%(D*q-2*A)==0: found.append(q)
    lo=lo_q+W0; w=mpz(10**6); m=2; ivs=0; maxdim=0
    while lo<=hi_q:
        hi=min(hi_q,lo+w-1)
        B=Dp*lo-Ap
        beta=math.log(int(B))/math.log(int(N2))
        if beta>=1: break    # x' > N2 impossible unless equal
        tt=max(1,round(m*(1/beta-1)))
        res,info=hg_interval(N2,Dp,Ap,int(lo),int(hi),int(B),m,tt)
        if log: print('IV lo-p1=%.3e w=%.2e m=%d t=%d beta=%.3f ok=%s'%(float(lo-lo_q),float(w),m,tt,beta,res is not None),file=log,flush=True)
        if res is None:
            if m<8: m+=1; continue
            w//=2; m=4
            if w<10**3: raise RuntimeError('cannot certify at lo=%d'%lo)
            continue
        ivs+=1; maxdim=max(maxdim,info['n'])
        for q in res:
            if N%(D*q-2*A)==0: found.append(int(q))
        lo=hi+1; w*=4
        if m>3: m-=1
    # tail (beta>=1): x' <= N2 bound means D'q-A' <= N2 -> q <= (N2+A')/D'; anything above is impossible
    return sorted(set(found)), dict(intervals=ivs,max_dim=maxdim)
def full_test(A,s,D,q,k,es_list,eb_max=200):
    """given q with L(q) | N_k: R-1 = (q s - k)/L ; test exact sigma equation for exponent pairs."""
    L=D*q-2*A
    if (q*s-k)%L: return []
    R=(q*s-k)//L+1; out=[]
    for es in es_list:
        for eb in range(2,eb_max+1):
            if 2*A*q**es*R**eb - s*S(q,es)*S(R,eb)==6: out.append(dict(q=int(q),es=es,R=int(R),eb=eb,R_prime=bool(is_prime(R))))
    return out
