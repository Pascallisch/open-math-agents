# NOTE: the |R-2|<K/(x-1) gap is claimed only for 0<E<=C, so it is counted only on those (N,C).
# Structural audit of the event process on ALL odd N in [3, LIM] (synthetic, not near-excess restricted).
import sys, time
from math import gcd
from events import *
LIM=int(sys.argv[1])
spf=list(range(LIM+1))
i=3
while i*i<=LIM:
    if spf[i]==i:
        for j in range(i*i,LIM+1,2*i):
            if spf[j]==j: spf[j]=i
    i+=2
def fac_sieve(n):
    f=[]
    while n>1:
        p=spf[n]; a=0
        while n%p==0: n//=p; a+=1
        f.append((p,a))
    return f
sig=[0]*(LIM+1)
for d in range(1,LIM+1):
    for m in range(d,LIM+1,d): sig[m]+=d

st=dict(N=0,cuts=0,exp1_blocks_single_event=0,cross_block_coincidences=0,errfail=0,dfail=0,eventcount_fail=0,
        partial_exp1=0,R2_cuts=0,R2_partial=0,finalD_fail=0,err_eq=0,
        partial_cuts=0,largest_partial_prime_lost_in_reduced_numerator=0,
        gap_lt_K_over_x1_fail=0,gap_checks_near_excess=0, closure_reduced_growth_violations=0, closure_events=0)
Cs=[1,6,157,100000]
t0=time.time()
for N in range(3,LIM+1,2):
    fac=fac_sieve(N); k=len(fac)
    ev=events(fac)
    e1=sum(1 for p,a in fac if a==1)
    st['exp1_blocks_single_event']+=e1
    # cross-block coincidence: an event value shared by two blocks would make len(ev) < (k + #blocks with a>=2)
    if len(ev) != k + sum(1 for p,a in fac if a>=2): st['cross_block_coincidences']+=1
    if len(ev)>2*k: st['eventcount_fail']+=1
    S=sig[N]
    M=k*2**(k-1)
    st['N']+=1
    D2=None
    for idx,x in enumerate(ev):
        U,D,ex,pa,un=state(fac,x)
        st['cuts']+=1
        lhs=abs(S*D-U*N)*(x-1); rhs=M*N*D
        if lhs > rhs: st['errfail']+=1
        if lhs == rhs: st['err_eq']+=1
        if idx+1<len(ev): U2,D2,ex2,pa2,un2=state(fac,ev[idx+1])
        else: U2,D2=S,N
        if D2 > x*D: st['dfail']+=1
        # closure event: block changes from partial to exact
        if idx+1<len(ev) and len(pa2)<len(pa) and not any(ev[idx+1]==p for p,a in fac):
            st['closure_events']+=1
            g1=gcd(U,D); g2=gcd(U2,D2)
            if D2//g2 > x*(D//g1): st['closure_reduced_growth_violations']+=1
        if U==2*D:
            st['R2_cuts']+=1
            if pa: st['R2_partial']+=1
        for p,a in pa:
            if a<2: st['partial_exp1']+=1
        if pa:
            st['partial_cuts']+=1
            P=max(p for p,a in pa)
            g=gcd(U,D)
            if (U//g)%P==0 and (D//g)%P!=0: pass
            else: st['largest_partial_prime_lost_in_reduced_numerator']+=1
        # strict gap |R-2| < K/(x-1) for every C
        E=S-2*N
        for C in Cs:
            K=C+M
            if 0<E<=C:
                st['gap_checks_near_excess']+=1
                if abs(U-2*D)*(x-1) >= K*D: st['gap_lt_K_over_x1_fail']+=1
    if D2!=N: st['finalD_fail']+=1
print(st, 'secs', round(time.time()-t0,1))
