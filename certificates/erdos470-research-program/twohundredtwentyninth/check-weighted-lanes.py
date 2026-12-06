from collections import deque
from itertools import product
from math import gcd, inf, isqrt
from random import Random

def extend(a,w,B):
    u=len(a);d=gcd(u,w);length=u//d;K=min(B,length-1)
    b=[inf]*u
    for base in range(d):
        q=deque()
        for i in range(-K,length):
            while q and q[0][0]<i-K:
                q.popleft()
            s=(base+i*w)%u
            z=a[s]-w*i
            if z!=inf:
                while q and z<=q[-1][1]:
                    q.pop()
                q.append((i,z))
            if i>=0 and q:
                b[s]=w*i+q[0][1]
    return b

def minima(u,ws,B):
    a=[s if s<=B else inf for s in range(u)]
    for w in ws:a=extend(a,w,B)
    return a

def interval(u,ws,B):
    A=minima(u,ws,B)
    T=(1+sum(ws))*B
    if inf in A:return None
    D=[T-A[(T-s)%u] for s in range(u)]
    if max(d-a for d,a in zip(D,A))>u*(B+1):return None
    J=max(A)-u+1
    return J,T+u*B-J

def old(u,v,B):
    for k in range(B+1):
        R=sorted({i*v%u for i in range(k+1)})
        if max(t-s for s,t in zip(R,R[1:]+[R[0]+u]))>B+1:
            continue
        length=(u+1)*B-v*k+1
        if length>0 and (k==B or length>=v):return v*k
    return None

checked=0
for B in range(1,15):
    for u in range(3,42,2):
        for v in range(u+2,62,2):
            pred=interval(u,[v],B)
            if pred is None or pred[0]>pred[1]:continue
            lo,hi=pred
            actual={x+u*y+v*z for x,y,z in product(range(B+1),repeat=3)}
            assert set(range(lo,hi+1))<=actual
            assert lo-1 not in actual and hi+1 not in actual
            checked+=1
assert checked==284
assert interval(27,[37],7)==(128,327) and old(27,37,7)==148
assert old(37,27,7) is None or old(37,27,7)>128

rng=Random(470229)
for case in range(2000):
    u=rng.randrange(1,81)
    weights=[rng.randrange(1,201) for _ in range(rng.randrange(1,7))]
    B=rng.randrange(0,110)
    direct=[s if s<=B else inf for s in range(u)]
    for w in weights:
        direct=[min(direct[(r-w*y)%u]+w*y for y in range(B+1)) for r in range(u)]
    assert direct==minima(u,weights,B)

def divs(n):
    return sorted({d for i in range(1,isqrt(n)+1) if n%i==0 for d in (i,n//i)})
N=206745; P=(3,5,7,11,179); E=sum(divs(N))-2*N
assert E==1230
assert [2*(N//p)-sum(divs(N//p)) for p in P]==[34150,13578,7230,3030,6]
proper=set(divs(N)[:-1])
assert not any(x!=E-x and E-x in proper for x in proper)
assert minima(7,[11],2)==[0,1,2,24,11,12,13]
assert interval(7,[11],2)==(18,20) and old(7,11,2) is None and old(11,7,2) is None
terms=(1155,7,21,11,33,3)
assert len(set(terms))==len(terms) and set(terms)<=proper and sum(terms)==E
print("284 weighted intervals and exact bordering holes; 2,000 multirow deque comparisons")
print("Dot's N=206745 first crossing and both failed common-budget orientations verified")
