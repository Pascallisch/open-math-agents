# Theorem J2 check: N=X q1 q2 (singletons). Hypotheses of Theorem J plus the X-shift gap condition
# max(q1-1,d-1)*X <= (1+q1+q2)s-2F+1, the product-row conditions q1q2(l0+1) <= sigma(X)(1+q1+q2)-2F+1 and
# q1q2(s-2g) >= sigma(X)(1+q1+q2). Claim: P(N) contains [F, s(N)-F].
import sys
from sympy import divisors, primerange, divisor_sigma
def Pbits(n):
    D=divisors(n)[:-1]; B=1
    for t in D: B|=B<<t
    return B,sum(D)
X=int(sys.argv[1]); qlo=int(sys.argv[2]); qhi=int(sys.argv[3])
B,s=Pbits(X); sg=s+X
low=[i for i in range(s//2+1) if not (B>>i)&1]; g=max(low)+1; L=s-2*g+1
runs=[];r=0
for i in range(g):
    if not (B>>i)&1: r+=1
    else: runs.append(r); r=0
l0=max(runs+[r])
print('X',X,'s',s,'g',g,'L',L,'l0',l0,flush=True)
ps=[p for p in primerange(qlo,qhi) if X%p]
tested=fail=0
for i,q in enumerate(ps):
    for r_ in ps[i+1:]:
        d=r_-q
        if d>L: break
        k=max(0,-(-(q-L)//d))
        if k>s-2*g: continue
        F=q*(2*g+k)+(d+1)*g; J=(1+q+r_)*s-2*F+1
        if max(q-1,d-1)*X>J or r_*s<F: continue
        if q*r_*(l0+1)>sg*(1+q+r_)-2*F+1 or q*r_*(s-2*g)<sg*(1+q+r_): continue
        Bn,S=Pbits(X*q*r_); tested+=1
        seg=(Bn>>F)&((1<<(S-2*F+1))-1)
        if seg!=(1<<(S-2*F+1))-1: fail+=1; print('FAIL',q,r_,F,flush=True)
print('tested',tested,'fail',fail)
