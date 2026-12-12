# Replay of Dot's synthetic control (19444f3c, Reproduction paragraph), exact integers.
from math import gcd
from events import *
primes=[3,5,7,11,13,17,31,67,127,257,65537,1000003]
Ctab=[1,6,157,100000]
masks=[m for m in range(1,1<<12) if m not in (2,)]  # placeholder, replaced below
# "nonempty masks 1,4,7,..." : ambiguous; try arithmetic progression 1,4,7,...,4093 and all nonempty masks.
def run(masklist):
    configs=cuts=merged=0; fails=dict(err=0,Dgrowth=0,finalD=0,gap=0,local=0)
    for mask in masklist:
        sel=[i for i in range(12) if mask>>i & 1]
        for j in range(4):
            fac=[]
            for i in sel:
                a=1+((7*i+5*j+mask)%13)
                fac.append((primes[i],a))
            k=len(fac); N=prod(fac); S=sigma(fac); M=k*2**(k-1); C=Ctab[j]; K=C+M
            ev=events(fac); configs+=1
            merged+=sum(1 for p,a in fac if a==1)
            for idx,x in enumerate(ev):
                U,D,ex,pa,un=state(fac,x); cuts+=1
                if abs(S*D-U*N)*(x-1) > M*N*D: fails['err']+=1
                D2 = state(fac,ev[idx+1])[1] if idx+1<len(ev) else N
                if D2>x*D: fails['Dgrowth']+=1
                if abs(U-2*D)*(x-1) >= K*D and 0<S-2*N<=C: fails['gap']+=1
            if D2!=N: fails['finalD']+=1
    return dict(configs=configs,cuts=cuts,merged_same_block=merged,fails=fails)
prog=list(range(1,4096,3))
allm=list(range(1,4096))
print('progression 1,4,7..:', len(prog), run(prog))
print('all nonempty masks:', len(allm), run(allm))
