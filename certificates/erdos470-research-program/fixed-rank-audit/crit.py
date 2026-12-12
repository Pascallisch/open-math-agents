# Item 2: complement criterion. For abundant N with E=sigma(N)-2N>0:
#   N semiperfect  <=>  E is a sum of a subset of the proper divisors of N.
# Check on all odd abundant N<=LIM with E<=C, plus all weird numbers (even) <= LIMW, plus all abundant N<=LIMW.
import sys
from common import *
LIM=int(sys.argv[1]); LIMW=int(sys.argv[2])
M=max(LIM,LIMW)
sig,spf=sieve_sigma(M)
def check(N):
    E=sig[N]-2*N
    pd=[d for d in divisors(N) if d<N]
    semi=bool((subset_sums(pd,N)>>N)&1)
    esub=bool((subset_sums(pd,E)>>E)&1) if E>0 else None
    return E,semi,esub,pd
mis=0; n_odd=0; odd_weird=[]
for N in range(3,LIM+1,2):
    if sig[N]<=2*N: continue
    E,semi,esub,pd=check(N); n_odd+=1
    if semi!=esub: mis+=1
    if not semi: odd_weird.append(N)
print('odd abundant N<=',LIM,':',n_odd,'complement-criterion mismatches',mis,'odd weird found',odd_weird)
mis=0; nab=0; weird=[]; prim_weird=[]
for N in range(2,LIMW+1):
    if sig[N]<=2*N: continue
    E,semi,esub,pd=check(N); nab+=1
    if semi!=esub: mis+=1
    if not semi:
        weird.append(N)
        if all(sig[d]<=2*d for d in pd): prim_weird.append(N)
print('all abundant N<=',LIMW,':',nab,'mismatches',mis)
print('weird numbers <=',LIMW,':',weird)
print('primitive weird:',prim_weird)
# weakened criteria tests on odd abundant semiperfect N: 
# W1: 'E is itself a proper divisor of N'  (single-divisor weakening)
# W2: 'E is a subsum using only divisors <= E'  (trivial restriction, equals criterion) skip
# W3: 'E divides N' 
# W4: 'some proper divisor d of N has sigma(d)-d = E' i.e. E is the sum of proper divisors of a divisor (aliquot weakening)
from collections import Counter
cnt=Counter(); cex={}
for N in range(3,LIM+1,2):
    if sig[N]<=2*N: continue
    E,semi,esub,pd=check(N)
    if not semi: continue
    prim=all(sig[d]<=2*d for d in pd)
    tests={'W1_E_is_proper_divisor': E in pd,
           'W3_E_divides_N': N%E==0,
           'W4_E_is_aliquot_of_a_divisor': any(sig[d]-d==E for d in pd+[N]),
           'W5_E_is_sum_of_distinct_prime_power_divisors': None}
    for k,v in tests.items():
        if v is None: continue
        if not v:
            cnt[k]+=1
            cex.setdefault(k,(N,E,prim,pd))
    cnt['semi_total']+=1
print(dict(cnt))
for k,v in cex.items(): print('counterexample',k,': N=',v[0],'E=',v[1],'primitive=',v[2],'proper divisors=',v[3])
