"""Exact per-b bounds for P28 (see README).  For b in the P27b M0 list:
 a_P(b): branch P (p0<p<2p0, j=Dp-2A>0) has no solution for a with p0^(a-1) > 2As  [B3 + dist(Q,Z)>=1/j]
 a_R(b): branch R (r<2p0 singleton, p>3s/(4D)) has no solution for a with (3s/(4D))^a >= s(2p0+1)  [B4]
 J_max(b,a): if M0_b is excluded (every M<L_b impossible), branch P needs M=p^a r>=L_b, and
             M < (2A p^a+6)(p-1)/j <= (2A(2p0)^a+6)(2p0)/j, so j <= J_max=(2A(2p0)^a+6)(2p0)//L_b,
             i.e. p <= (2A+J_max)/D.  P-branch residual = primes p in (2A/D, (2A+J_max)/D].
"""
import sys, json
sys.path.insert(0,'../p27')
from gmpy2 import mpz
from core1 import A_of
M0={}
for l in open('../p27b/m0.jsonl'):
    r=json.loads(l); M0[r['b']]=r
out=[]
for b in sorted(M0):
    A,s,D=A_of(b); p0=2*A//D  # floor(2A/D); 2p0 below means 2*p0+2 (safe upper)
    P2=2*p0+2
    aP=2
    while not (p0**(aP-1) > 2*A*s): aP+=1      # first a with no branch-P solution; all a>=aP excluded
    Pmin=(3*s)//(4*D)
    aR=2
    while not (Pmin**aR >= s*(2*p0+3)): aR+=1  # all a>=aR excluded in branch R
    c=M0[b]['c']; L=s//c
    excl='excluded' in M0[b]['status']
    res=[]
    for a in range(2,aP):
        J=(2*A*P2**a+6)*P2//L if excl else None
        res.append(dict(a=a,J_max=None if J is None else int(J),p_width=None if J is None else int(J//D)))
    out.append(dict(b=b,M0_excluded=excl,a_P_first_excluded=aP,a_R_first_excluded=aR,P_residual=res))
    print(b,excl,'aP',aP,'aR',aR,[(x['a'],x['p_width']) for x in res])
json.dump(out,open('bounds.json','w'))
