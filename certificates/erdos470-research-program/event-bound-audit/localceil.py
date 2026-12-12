# Local ceiling sharpness: near-excess odd N (0<E<=C) and Dot-style synthetic configs.
# Counts cuts with g>0 where x equals the ceiling ceil(KD/g), and where x would exceed floor-type or ceil(KD/g)-1 variants.
import sys
from math import ceil, floor
from fractions import Fraction
from events import *
LIM=int(sys.argv[1])
sig=[0]*(LIM+1)
for d in range(1,LIM+1):
    for t in range(d,LIM+1,d): sig[t]+=d
st=dict(pairs=0,cuts_g_pos=0,tight=0,violate_ceil=0,would_violate_ceil_minus_1=0,would_violate_floor=0, cuts_R2=0)
tight_ex=[]
for N in range(3,LIM+1,2):
    E=sig[N]-2*N
    if E<=0: continue
    fac=factor(N); k=len(fac); M=k*2**(k-1); ev=events(fac)
    for C in range(E, E+40):
        K=C+M; st['pairs']+=1
        for x in ev:
            U,D,ex,pa,un=state(fac,x)
            g=abs(U-2*D)
            if g==0: st['cuts_R2']+=1; continue
            st['cuts_g_pos']+=1
            t=Fraction(K*D,g); lc=ceil(t)
            if x>lc: st['violate_ceil']+=1
            if x==lc:
                st['tight']+=1
                if len(tight_ex)<8: tight_ex.append((N,E,C,x,str(t)))
            if x>lc-1: st['would_violate_ceil_minus_1']+=1
            if x>floor(t): st['would_violate_floor']+=1
print(st); print('tight examples (N,E,C,x,KD/g):',tight_ex)
