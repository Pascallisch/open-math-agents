# For odd N<=LIM with E>0 whose LAST event is a closing x=p^a: record g=|U-2D|=|p E(m)+2m| and D=m(p-1), m=N/p^a.
import sys, math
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
cnt=0; G=Counter(); small=[]
for N in range(3,LIM+1,2):
    fac=fact(N); E=sigma(fac)-2*N
    if E<=0: continue
    ev=events(fac); x=ev[-1]
    U,D,ex,pa,un=state(fac,x)
    cl=[(p,a) for p,a in pa if p**a==x]
    if not cl: continue
    p,a=cl[0]; m=N//x
    Em=sigma(fact(m))-2*m if m>1 else -1
    g=abs(U-2*D); assert g==abs(p*Em+2*m) and D==m*(p-1) and not un and len(pa)==1
    cnt+=1; G[g]+=1
    small.append((g,D,N,E,p,a,m,Em))
print('odd N<=%d, E>0, last event a closing: %d; identity U-2D=pE(m)+2m and D=m(p-1) checked'%(LIM,cnt))
print('g counts',sorted(G.items())[:10])
small.sort(key=lambda t:(t[0],-t[1]))
for t in small[:12]: print('g=%d D=%d N=%d E=%d p=%d a=%d m=%d E(m)=%d'%t)
big=sorted(small,key=lambda t:-t[1])[:8]
print('largest D:')
for t in big: print('g=%d D=%d N=%d E=%d p=%d a=%d m=%d E(m)=%d  log g/log D=%.3f'%tuple(t+(math.log(t[0])/math.log(t[1]),)))
