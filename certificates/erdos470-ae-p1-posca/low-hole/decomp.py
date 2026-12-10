# Structural decomposition for A = M*q (q prime, q not dividing M):
#   proper divisors of A = (all divisors of M) U q*(proper divisors of M), disjoint.
#   => bank(A) = F + q*P,  F = subset sums of all divisors of M (0..sigma(M)),  P = proper-divisor bank of M (0..T_M).
# Hence for c in [0,q):  q*y + c in bank(A)  <=>  exists k>=0: y-k in P and k*q + c in F.
# This script (1) verifies the decomposition against the direct bitset, (2) lists, for each y, the hole offsets c.
import sys, json
sys.path.insert(0,'.')
from bank import divisors,bank
from holes import hole_list
def subset(b,T):
    hs=set(hole_list(b,T)); return set(range(T+1))-hs
def core(M):
    ds,_=divisors(M); sM=sum(ds)
    return subset(bank(ds),sM), subset(bank(ds[:-1]),sM-M), sM, sM-M
def inbank_decomp(F,P,sM,q,n):
    # n = q*y + c
    y,c=divmod(n,q)
    return any((y-k) in P and (k*q+c) in F for k in range(0, sM//q+1) if y-k>=0)
if __name__=='__main__':
    M=int(sys.argv[1]); 
    F,P,sM,TM=core(M)
    for q in map(int,sys.argv[2:]):
        A=M*q; dA,_=divisors(A); T=sum(dA[:-1])
        direct=subset(bank(dA[:-1]),T)
        mism=[n for n in range(T+1) if (n in direct)!=inbank_decomp(F,P,sM,q,n)]
        print(json.dumps(dict(M=M,q=q,A=A,T=T,decomposition_mismatches=len(mism),first=mism[:5])))
