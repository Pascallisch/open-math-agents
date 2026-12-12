# Near-excess audit: odd N<=LIM with 0<E<=CMAX. Checks gap, event bound x<=KD, local ceiling, monotonicity bound, R=2 rule.
from fractions import Fraction
import sys, time
from math import gcd, ceil, floor
from events import *
LIM=int(sys.argv[1]); CMAX=int(sys.argv[2])
sig=[0]*(LIM+1)
for d in range(1,LIM+1):
    for m in range(d,LIM+1,d): sig[m]+=d
st=dict(near=0,cuts=0,gap_fail=0,event_bound_fail=0,local_ceiling_fail=0,local_ceiling_tight=0,
        mono_applicable=0,mono_fail=0,R2_cuts=0,global_fail=0,min_slack=None)
examples=[]
t0=time.time()
for N in range(3,LIM+1,2):
    E=sig[N]-2*N
    if not (0<E<=CMAX): continue
    fac=factor(N); k=len(fac); ev=events(fac); S=sig[N]
    M=k*2**(k-1)
    for C in range(E, max(CMAX,E)+1):
        K=C+M
        st['near']+=1
        for idx,x in enumerate(ev):
            U,D,ex,pa,un=state(fac,x)
            st['cuts']+=1
            if abs(U-2*D)*(x-1) >= K*D: st['gap_fail']+=1
            if x > K*D:
                st['event_bound_fail']+=1; examples.append(('event',N,C,x,K,D))
            g=abs(U-2*D)
            if g>0:
                lc=ceil(Fraction(K*D,g))
                if x>lc: st['local_ceiling_fail']+=1; examples.append(('local',N,C,x,lc))
                if x==lc: st['local_ceiling_tight']+=1
            else:
                st['R2_cuts']+=1
            if not pa and U>2*D:
                st['mono_applicable']+=1
                mb=floor(Fraction(C*D,U-2*D))
                if N>mb: st['mono_fail']+=1; examples.append(('mono',N,C,x,mb))
        if N > K**(4**k-1): st['global_fail']+=1
from fractions import Fraction
print(st,'secs',round(time.time()-t0,1)); print(examples[:10])
