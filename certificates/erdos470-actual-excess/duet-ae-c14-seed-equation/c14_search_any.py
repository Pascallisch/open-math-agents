# AE-C14: exhaustive search of 104 sigma(K) = 105 K - 1 with every prime of K > 315 and omega(K) <= W,
# exponents of all but the largest prime <= EMAX; the largest prime power is solved exactly by the
# last-prime-power lemma (unique p, exponent from sigma(p^(e-1)) = (g-1)/h), so its exponent is unrestricted.
import sys
from sympy import isprime, primerange, divisors
W=int(sys.argv[1]); EMAX=int(sys.argv[2]); PMAX=int(sys.argv[3]) if len(sys.argv)>3 else 10**6
PRUNE=len(sys.argv)>4 and sys.argv[4]=='prune'
# ANY-CLOSE variant: the closing prime power may be any prime > FLOOR not dividing A (not only the largest).
# Coverage: every K with omega = W in which all exponents but one are <= EMAX.
import os
a=int(os.environ.get('C14_A','104')); FLOOR=int(os.environ.get('C14_FLOOR','315'))
primes=list(primerange(FLOOR+1,PMAX))
from sympy import primefactors
BAD=primefactors(a+1)  # sigma(K) = 1 mod (a+1), so no prime of a+1 divides any sigma(p^e)
def bad(x): return any(x%r==0 for r in BAD)
sols=[];nodes=[0]*(W+1);closes=0
def close(A,sA,pmin):
    global closes
    g=(a+1)*A-a*sA
    if g<1: return
    if g==1:
        p=a*sA+1
        if p>FLOOR and A%p and isprime(p): sols.append((A,p,'any e'))
        return
    p=1+(a*sA)//g; h=(a*sA)%g
    if p<=FLOOR or A%p==0 or h==0 or (g-1)%h: return
    d=(g-1)//h; s=1; pe=1; e=1
    while s<d: pe*=p; s+=pe; e+=1
    # now s = sigma(p^(e-1)) = d, pe = p^(e-1); the last prime power is p^e
    if s!=d or not isprime(p): return
    pe_last=pe*p; s_last=s+pe_last; K=A*pe_last
    if PRUNE and bad(s_last): return
    assert a*sA*s_last==(a+1)*K-1
    closes+=1
    sols.append((A,p,e))
def rec(A,sA,lastp,k):
    nodes[k]+=1
    if k>=1: close(A,sA,lastp)
    if k+1>=W: return
    rem=W-k
    for p in primes:
        if p<=lastp: continue
        if (sA/A)*(p/(p-1))**(rem-1)*(P0/(P0-1)) <= (a+1)/a*(1-1e-12): break
        s=1;pe=1
        for e in range(1,EMAX+1):
            pe*=p; s+=pe
            if PRUNE and bad(s): continue
            if a*sA*s>=(a+1)*A*pe: break
            rec(A*pe,sA*s,p,k+1)
    else:
        print("WARNING: prime list exhausted at level",k,"A=",A)
P0=primes[0]
rec(1,1,FLOOR,0)
print(f"W={W} EMAX={EMAX}: nodes by level {nodes}, exact closings {closes}, solutions {sols}")
