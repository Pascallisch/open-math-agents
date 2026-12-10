# Block (layer) analysis for A = M*q, M = 1485.  Uses the verified product decomposition
#   n = q*y + c in bank(A)  <=>  exists k>=0: (y-k) in P and (k*q + c) in F,
# F = subset sums of all divisors of M, P = proper-divisor subset sums of M.
# For each block index y with the whole block [q*y, q*y+q) in the lower half (2*q*(y+1) <= T),
# lists the offsets c in [0,q) that are holes, and groups blocks by their hole-offset pattern.
import sys
sys.path.insert(0,'.')
from decomp import core
from cert import runs
from collections import defaultdict
M=1485
F,P,sM,TM=core(M)
for q in map(int,sys.argv[1:]):
    T=sM+q*TM
    bytype=defaultdict(list); y=0
    while 2*q*(y+1) <= T:
        hc=tuple(c for c in range(q) if not any((y-k) in P and (k*q+c) in F for k in range(sM//q+1) if y-k>=0))
        bytype[hc].append(y); y+=1
    nb=sum(len(v) for k,v in bytype.items() if k)
    print(f'q={q} T={T} complete lower-half blocks y=0..{y-1}: {y}; blocks containing a hole: {nb}')
    for hc,ys in sorted(bytype.items(), key=lambda kv: kv[1][0]):
        if not hc: continue
        yl = ys if len(ys)<=30 else ys[:10]+['...']+[len(ys)]
        print('   blocks y =',yl,' hole offsets c (runs):',runs(list(hc)))
