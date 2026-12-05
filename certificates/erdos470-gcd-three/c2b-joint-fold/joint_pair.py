# Theorem J check: X odd with P(X) containing [g,s-g]; q<r fresh primes, delta=r-q<=L=s-2g+1,
# k=max(0,ceil((q-L)/delta))<=s-2g, F=q(2g+k)+(delta+1)g. If (q-1)X <= (1+q+r)s-2F+1 and r*s>=F,
# claim P(Xqr) contains [F, sigma(Xq)] (and by symmetry its mirror).
import sys
from sympy import divisors, primerange, divisor_sigma
def Pbits(n):
    D=divisors(n)[:-1]; B=1
    for t in D: B|=B<<t
    return B,sum(D)
X=int(sys.argv[1]); qmax=int(sys.argv[2])
B,s=Pbits(X); low=[i for i in range(s//2+1) if not (B>>i)&1]; g=max(low)+1; L=s-2*g+1
print('X',X,'s',s,'g',g,'L',L,'low holes',low,flush=True)
tested=fail=0; tight=None
ps=[p for p in primerange(L+1,qmax) if X%p]
for i,q in enumerate(ps):
    for r in ps[i+1:]:
        d=r-q
        if d>L: break
        k=max(0,-(-(q-L)//d))
        if k>s-2*g: continue
        F=q*(2*g+k)+(d+1)*g
        if (q-1)*X>(1+q+r)*s-2*F+1 or r*s<F: continue
        Bn,S=Pbits(X*q*r); top=int(divisor_sigma(X*q))
        tested+=1
        seg=(Bn>>F)&((1<<(top-F+1))-1)
        if seg!=(1<<(top-F+1))-1:
            fail+=1; print('FAIL',q,r,F,top,flush=True)
        j=F
        while j>0 and (Bn>>(j-1))&1: j-=1
        tight=(F-j) if tight is None else min(tight,F-j)
print('tested',tested,'fail',fail,'min extra coverage below F',tight)
