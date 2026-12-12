import sys
from math import gcd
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
ncl=0; g1=[]; minE=None
for N in range(3,LIM+1,2):
    fac=fact(N); E=sigma(fac)-2*N
    if E<=0: continue
    for x in events(fac):
        U,D,ex,pa,un=state(fac,x)
        if not any(p**a==x for p,a in pa): continue
        ncl+=1
        g=abs(U-2*D)
        if g==1:
            g1.append((N,E,x,U,D,fac,ex,pa,un))
print('odd N<=%d, E>0: closing cuts %d; closing cuts with |U-2D|=1: %d'%(LIM,ncl,len(g1)))
for r in g1: print(r)
