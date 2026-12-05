from math import isqrt

def primes(p):return p>1 and all(p%d for d in range(2,isqrt(p)+1))
C=315;F,U=3,306;W=U-F+1
old=[d for d in range(1,C) if C%d==0]
paths={0:()}
for d in old:
    for s,w in list(paths.items()):
        if s+d not in paths:paths[s+d]=w+(d,)
assert all(t in paths for t in range(F,U+1))
P=[p for p in range(10001,15001,2) if primes(p)][:200];m=len(P)
assert m==200 and min(P)>W and max(b-a for a,b in zip(P,P[1:]))<=W
L=[0]
for p in P:L.append(L[-1]+p)
H=[L[m]-L[m-k] for k in range(m+1)]
D=[L[k+1]-H[k] for k in range(m)]
k0=next(k for k in range((m+1)//2) if D[k]<=W)
assert all(d<=W for d in D[k0:m-k0])
lo,hi=F+L[k0],U+L[m]-L[k0]
t=600000
assert lo<=t<=hi
k=next(j for j in range(k0,m-k0+1) if F+L[j]<=t<=U+H[j])
idx=list(range(k));value=L[k];moves=0
while value<t-U:
    j=next(i for i in reversed(range(k)) if idx[i]<(idx[i+1]-1 if i+1<k else m-1))
    b=idx[j];idx[j]+=1;value+=P[b+1]-P[b];moves+=1
old_choice=paths[t-value]; selected=tuple(P[i] for i in idx)
assert len(selected)==k and len(set(old_choice+selected))==len(old_choice)+k and sum(old_choice+selected)==t
assert moves<=k*(m-k)
print('m',m,'min/max primes',P[0],P[-1],'largest gap',max(b-a for a,b in zip(P,P[1:])))
print('first merging k',k0,'D(k−1),D(k)',D[k0-1],D[k0])
print('certified interval',lo,hi,'width',hi-lo+1)
print('target',t,'prime count',k,'moves',moves,'old divisor remainder',sum(old_choice),'verified')
