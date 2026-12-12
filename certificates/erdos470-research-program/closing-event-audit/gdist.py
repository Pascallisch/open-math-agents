# exact check: distribution of g=|U-2D| (unreduced) and reduced |P-2Q| at CLOSING cuts, odd N<=LIM with E>0
import sys
from math import gcd
from collections import Counter
from events import *
LIM=int(sys.argv[1])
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
ncl=0; G=Counter(); GR=Counter(); best={}
for N in range(3,LIM+1,2):
    fac=fact(N); E=sigma(fac)-2*N
    if E<=0: continue
    for x in events(fac):
        U,D,ex,pa,un=state(fac,x)
        if not any(p**a==x for p,a in pa): continue
        ncl+=1; g=abs(U-2*D); gg=gcd(U,D); gr=g//gg
        G[g]+=1; GR[gr]+=1
        if g<=4 and (g not in best or D>best[g][1]): best[g]=(N,D,x,U,E,fac)
        if gr==1 and D//gg>best.get('red1',(0,0))[1]: best['red1']=(N,D//gg,D,x,U,E,fac,g)
print('LIM',LIM,'closing cuts',ncl)
print('unreduced g counts',sorted(G.items())[:8])
print('reduced |P-2Q| counts',sorted(GR.items())[:8])
for k,v in best.items(): print('largest D with g=%s:'%k, v)
