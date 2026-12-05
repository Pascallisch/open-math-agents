# C2-A digit certificate. H odd deficient, d=2H-sigma(H), q prime not dividing H, b>=1, N=H q^b abundant.
# E(N) = r q^(b-1) + sigma(H)(q^(b-1)-1)/(q-1), r = sigma(H) - d q.
# Theorem Q (generalized borrow: r_0=r, r_{k+1}=q r_k+sigma, use the first r_k>=0, k<=b-1):
# Theorem Q: if r>=0 and r in Y(H) -> semiperfect (digits sigma,...,sigma,r in base q, top row unused).
#            if r<0 (b>=2) and r'=sigma+q r in [0,sigma] and r' in Y(H) -> semiperfect.
# Exact check: E in sum_{i=0}^{b} q^i Y(H) using proper divisors only (row b may not use q^b*H).
import sys
from functools import lru_cache
from sympy import divisors, primerange, divisor_sigma as S
def Ybits(ds):
    B=1
    for x in ds: B|=B<<x
    return B
HMAX=int(sys.argv[1]); BMAX=int(sys.argv[2])
stats=dict(cases=0,cert=0,cert_wrong=0,nocert_semi=0,weird=0)
exc=[]
for H in range(3,HMAX+1,2):
    sg=int(S(H)); d=2*H-sg
    if d<=0: continue
    dsH=divisors(H); YH=Ybits(dsH); YHp=Ybits(dsH[:-1])   # YHp: without H itself (top row)
    for q in primerange(3, (2*H)//d+2):
        if H%q==0: continue
        for b in range(1,BMAX+1):
            N=H*q**b; E=int(S(N))-2*N
            if E<=0: continue
            stats['cases']+=1
            r=sg-d*q
            # generalized: r_0=r, r_{k+1}=q r_k + sigma; first nonnegative r_k (k<=b-1) must lie in Y(H)
            rk=r; k=0
            while rk<0 and k<b-1: rk=q*rk+sg; k+=1
            cert= 0<=rk<=sg and (YH>>rk)&1==1
            # exact: digits t_0..t_b, t_i in Y(H) for i<b, t_b in Y(H minus H)
            @lru_cache(None)
            def rep(x,i):
                if i==b: return x<=sg and ((YHp>>x)&1)==1
                lo=x%q
                for t in range(lo,min(x,sg)+1,q):
                    if (YH>>t)&1 and rep((x-t)//q,i+1): return True
                return False
            semi=rep(E,0)
            if cert:
                stats['cert']+=1
                if not semi: stats['cert_wrong']+=1; print("CERT WRONG",H,q,b,flush=True)
            elif semi: stats['nocert_semi']+=1
            else:
                stats['weird']+=1; print("WEIRD",H,q,b,E,flush=True)
            if not cert and len(exc)<40: exc.append((H,q,b,r,semi))
print(stats); print("first non-certified:",exc)
