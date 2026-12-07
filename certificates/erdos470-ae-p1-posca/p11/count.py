import math, sys, time
from math import isqrt
B=104*((317**5-1)//316); C=105*317**4; T=C/B
P=[n for n in range(943,6000) if all(n%d for d in range(2,isqrt(n)+1))]
lsat=[math.log(p/(p-1)) for p in P]; lone=[math.log(1+1/p) for p in P]
lt=math.log(T); eps=1e-9
cnt=0; nodes=0; t=time.time(); maxq=0
def rec(i0, k, slo, shi, last):
    global cnt,nodes,maxq
    nodes+=1
    left=7-k
    if left==0:
        if slo<=lt+eps and shi>=lt-eps: cnt+=1; maxq=max(maxq,last)
        return
    for i in range(i0,len(P)):
        # upper: take this and next left-1 primes saturated
        up=shi+sum(lsat[i:i+left])
        if up<lt-eps: break
        if slo+lone[i]>lt+eps: continue
        rec(i+1,k+1,slo+lone[i],shi+lsat[i],P[i])
rec(0,0,0.0,0.0,0)
print("supports",cnt,"nodes",nodes,"maxq",maxq,"secs",time.time()-t)
