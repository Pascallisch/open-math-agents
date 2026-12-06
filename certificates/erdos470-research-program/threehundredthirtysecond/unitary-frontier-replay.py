"""Independent Python replay: exact sterile frontier with unitary coprimality."""
import sys
from math import gcd,isqrt
from bisect import bisect_right
from array import array
U=int(sys.argv[1])
cut=100_000
a=bytearray(b'\1')*cut
a[:2]=b'\0\0'
for p in range(2,isqrt(cut-1)+1):
    if a[p]:a[p*p::p]=b'\0'*((cut-1-p*p)//p+1)
P=[j for j in range(7,cut) if a[j]]
# Store the upper bound on possible many-prime factors by suffix lengths, not floats.
AP=[];AQ=[]
for k in range(len(P)):
    prod=den=1
    V=[1];W=[1]
    for p in P[k:]:
        prod*=p
        if prod>U:break
        den*=p-1
        V.append(prod);W.append(den)
    AP.append(V);AQ.append(W)
def replay(B,numer,denom,full):
    nodes=blocked=0
    found=[]
    def extend(j,N,S,odd):
        nonlocal nodes,blocked
        nodes+=1
        if not full and S>=2*N:return
        if gcd(S,N)!=1:
            blocked+=1
            return
        right=N*numer;left=S*denom
        if left>right and (odd or not full):
            found.append((N,S))
        room=B//N
        for k in range(j,len(P)):
            p=P[k]
            if p>room:break
            t=bisect_right(AP[k],room)-1
            if left*AP[k][t]<=right*AQ[k][t]:break
            v=p;g=1+p;exp=1
            while v<=room:
                if (p%3==1 and exp%3!=2) or (p%3==2 and exp%2==0):
                    extend(k+1,N*v,S*g,odd^(p%3==1 and exp%3==1))
                v*=p;g+=v;exp+=1
    extend(0,1,1,0)
    print('mode',('full' if full else 'shell'),'B',B,'tree states',nodes,'gcd pruned',blocked,'leaves',len(found),flush=True)
    pass2=sum((sig&-sig)==2*((N+3)&-(N+3)) for N,sig in found) if full else 0
    if found:print('least case',min(found),'exact two-adic passes',pass2,flush=True)
    return tuple((nodes,blocked,len(found),pass2))
k=0;v=1
while v*100003<=U:v*=100003;k+=1
assert k>=1
big=replay(U,2,1,True)
tail=replay(U//cut,2*(cut-1)**k,cut**k,False)
print('large distinct prime bound',k)
if U==10**50:
    assert big==(91322,48557,0,0) and tail==(21503,10558,0,0)
if U==10**60:
    assert big==(1398882,797539,96,0) and tail==(361709,200764,0,0)
