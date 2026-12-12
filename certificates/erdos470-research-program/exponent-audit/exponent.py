# POSCA-10 exponent checks (exact integers). Usage: python3 exponent.py [LIM=200000]
import sys
from events import *
LIM=int(sys.argv[1]) if len(sys.argv)>1 else 200000
# (a) Abstract recurrence: D_0=1, x_t<=K D_{t-1}, D_t<=x_t D_{t-1}. The extremal choice x_t=K D_{t-1}, D_t=x_t D_{t-1}
#     gives exactly D_T=K^(2^T-1) for every K>=2, T<=16: the recurrence alone cannot give a smaller exponent.
ok=True
for K in range(2,40):
    for T in range(0,17):
        D=1
        for t in range(T):
            x=K*D; D=x*D
        ok &= (D==K**(2**T-1))
print('abstract extremal sequence attains K^(2^T-1) exactly (K<40,T<=16):',ok)
# (b) refined count: T=k+r<=2k, 2^(k+r)-1<=4^k-1 with equality iff r=k.
ok=all(((2**(k+r)-1)<=(4**k-1)) and (((2**(k+r)-1)==(4**k-1))==(r==k)) for k in range(1,30) for r in range(0,k+1))
print('2^(k+r)-1 <= 4^k-1, equality iff r=k (k<30):',ok)
# (c) Event count T = k + r on actual odd N<=LIM with E>0, and slack of x against K D, D_new against x D.
spf=list(range(LIM+1))
for i in range(2,int(LIM**0.5)+1):
    if spf[i]==i:
        for j in range(i*i,LIM+1,i):
            if spf[j]==j: spf[j]=i
def fact(n):
    f={}
    while n>1:
        p=spf[n]; f[p]=f.get(p,0)+1; n//=p
    return sorted(f.items())
nN=bad=0; worst_x=0.0; worst_D=0.0; exact_xD=0
import math
for N in range(3,LIM+1,2):
    fac=fact(N); S=sigma(fac)
    E=S-2*N
    if E<=0: continue
    nN+=1; k=len(fac); r=sum(1 for p,a in fac if a>=2); K=E+k*2**(k-1)
    ev=events(fac)
    if len(ev)!=k+r: bad+=1
    for t,x in enumerate(ev):
        U,D,_,_,_=state(fac,x)
        D2=state(fac,ev[t+1])[1] if t+1<len(ev) else N
        if D2==x*D: exact_xD+=1
        if D>1: worst_x=max(worst_x, math.log(x)/math.log(K*D))
print('odd N<=%d with E>0: %d; event count != k+r: %d'%(LIM,nN,bad))
print('cuts with D_new == x*D exactly (unseen exponent-one prime opened):',exact_xD)
print('max log(x)/log(K D) over cuts with D>1 (C=E, M=k2^(k-1)): %.4f'%worst_x)
