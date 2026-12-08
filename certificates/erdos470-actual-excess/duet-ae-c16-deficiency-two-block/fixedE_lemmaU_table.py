# AE-C16.6: at fixed actual excess E, a block Q = q^b (b >= 2) with N/q deficient is parametrised by k = kappa':
#   d = k t - E (t = sigma(q^(b-1))),  2M = q d + k = k sigma(Q) - qE,  sigma(M) = kQ - (q-1)E.
# Lemma T: 0 < k < d, i.e. k(t-1) > E.  Lemma U: k sigma(M)^(b-2) < d^(b-1).  Also d >= 7 (director, E18/E942).
# For each (E,q,b), print the least k allowed by Lemma T alone, by Lemma T + d>=7, and by Lemma T + Lemma U + d>=7,
# with the corresponding least d; k values are restricted to those making M a positive odd integer coprime to q (mod 4q check).
import sys
from sympy import primerange
def row(E,q,b):
    t=(q**b-1)//(q-1); Q=q**b; sQ=(q*Q-1)//(q-1)
    def ok_int(k):
        x=k*sQ-q*E
        return x>0 and x%2==0 and (x//2)%2==1 and (x//2)%q!=0
    def T(k): return k*(t-1)>E
    def D7(k): return k*t-E>=7
    def U(k):
        d=k*t-E; sM=k*Q-(q-1)*E
        return d>0 and sM>0 and k*sM**(b-2)<d**(b-1)
    res=[]
    for cond in (lambda k:T(k), lambda k:T(k) and D7(k), lambda k:T(k) and D7(k) and U(k)):
        k=1
        while not(ok_int(k) and cond(k)): k+=1
        res.append((k,k*t-E))
    return res
for E in map(int,sys.argv[1:]):
    print(f'== E={E}: (q,b): least admissible (k,d) under [T], [T,d>=7], [T,d>=7,U]; * marks where Lemma U removes cases')
    for q in primerange(3,60):
        for b in range(2,7):
            r=row(E,q,b)
            mark='*' if r[2]!=r[1] else ' '
            print(f'  {mark} q={q:2d} b={b}: T {r[0]}  T+d7 {r[1]}  T+d7+U {r[2]}')
