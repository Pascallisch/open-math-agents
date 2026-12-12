# POSCA-10: replay Dot's synthetic control (19444f3c) under both readings of the index i
# in exponent 1+((7i+5j+mask) mod 13), per Dot's convention statement in cddf950ec7.
# Usage: python3 index_reconcile.py   (exact integers; uses events.py from event-bound-audit)
from events import *
primes=[3,5,7,11,13,17,31,67,127,257,65537,1000003]
Ctab=[1,6,157,100000]
def run(reading):
    configs=cuts=merged=0; fails=dict(err=0,Dgrowth=0,finalD=0,gap=0,count_formula=0)
    for mask in range(1,4096,3):
        sel=[i for i in range(12) if mask>>i & 1]
        for j in range(4):
            fac=[]
            for pos,i in enumerate(sel):
                idx = pos if reading=='filtered' else i
                fac.append((primes[i],1+((7*idx+5*j+mask)%13)))
            k=len(fac); N=prod(fac); S=sigma(fac); M=k*2**(k-1); C=Ctab[j]; K=C+M
            ev=events(fac); configs+=1
            m=sum(1 for p,a in fac if a==1); merged+=m
            if len(ev)!=2*k-m: fails['count_formula']+=1
            D2=None
            for t,x in enumerate(ev):
                U,D,ex,pa,un=state(fac,x); cuts+=1
                if abs(S*D-U*N)*(x-1) > M*N*D: fails['err']+=1
                D2 = state(fac,ev[t+1])[1] if t+1<len(ev) else N
                if D2>x*D: fails['Dgrowth']+=1
                if abs(U-2*D)*(x-1) >= K*D and 0<S-2*N<=C: fails['gap']+=1
            if D2!=N: fails['finalD']+=1
    return dict(configs=configs,cuts=cuts,merged_same_block=merged,fails=fails)
for rd in ('filtered','original'):
    print(rd, run(rd))
