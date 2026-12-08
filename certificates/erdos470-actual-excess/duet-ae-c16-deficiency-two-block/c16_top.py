# AE-C16.3 targeted near-extremal search for odd strictly primitive abundant N = R p^a q^b, R fixed.
# Uses kappa' = 2PR - q delta >= 1 (delta = 2PR - sigma(PR) >= 1, the deficiency of PR), so q <= (2PR-1)/delta;
# small kappa' (large Q) means q just below 2PR/delta.  Scope per R: every prime p < 4R/d, p not dividing R;
# every a <= ACAP with PR deficient; the J largest primes q with p < q <= (2PR-1)/delta, q not dividing R;
# every b with Q^2 < 2qN (C9).  Exact tests: N abundant and N/r deficient for every prime r | N.
# Usage: c16_top.py R J ACAP
import sys, math, gmpy2
from sympy import factorint
R=int(sys.argv[1]); J=int(sys.argv[2]); ACAP=int(sys.argv[3])
fR=factorint(R)
def sg(f):
    s=1
    for r,e in f.items(): s*=(r**(e+1)-1)//(r-1)
    return s
sR=sg(fR); d=2*R-sR; assert d>=1
res=[]; ntest=0; np_=0
p=gmpy2.mpz(2)
while True:
    p=gmpy2.next_prime(p)
    if p*d>=4*R: break
    if R%p==0: continue
    np_+=1; pi=int(p)
    for a in range(1,ACAP+1):
        P=pi**a; sP=(pi*P-1)//(pi-1); delta=2*P*R-sR*sP
        if delta<=0: break
        q=gmpy2.mpz((2*P*R-1)//delta)+1; got=0
        while got<J:
            q=gmpy2.prev_prime(q) if hasattr(gmpy2,'prev_prime') else None
            if q is None or q<=p: break
            if R%int(q)==0: continue
            got+=1; qi=int(q); b=1
            while True:
                Q=qi**b; N=R*P*Q
                if Q*Q>=2*qi*N: break
                sQ=(qi*Q-1)//(qi-1); s=sR*sP*sQ; ntest+=1
                if s>2*N:
                    f=dict(fR); f[pi]=a; f[qi]=b; ok=True
                    for r in f:
                        g=dict(f); g[r]-=1
                        if g[r]==0: del g[r]
                        if sg(g)>=2*(N//r): ok=False; break
                    if ok: res.append((round(math.log(R)/math.log(N),5),N,(pi,a),(qi,b),'kappa_prime',2*P*R-qi*delta,'E',s-2*N))
                    elif sR*sP*((qi*(Q//qi)-1)//(qi-1))>=2*(N//qi): break
                b+=1
res.sort()
print(f'R={R} d={d} primes p={np_} J={J} ACAP={ACAP} tested={ntest} strictly primitive={len(res)}')
for x in res[:12]: print(x)
