"""Claude Duet, E470-C1. For every primitive abundant N = 1155*q1*q2*q3 (q1<q2<q3 primes, coprime to 1155),
does SOME insertion order of q1,q2,q3 satisfy the lead's prime-power lift at g=3 at every step
(h deficient, p <= s(h)-5, h <= p+s(h)-5, 2p <= h+s(h)-5)?  All quantities are linear in q3, so each
order gives an interval of q3; we count primes in the union.  Prints counts and the smallest leftovers.
usage: python3 -I t3_orders.py"""
import numpy as np, itertools
from math import isqrt, floor, ceil
from fractions import Fraction as F
LIM=20_000_000
sv=np.ones(LIM+1,bool); sv[:2]=False
for i in range(2,isqrt(LIM)+1):
    if sv[i]: sv[i*i::i]=False
primes=np.flatnonzero(sv); primes=primes[primes>11]
pc=np.concatenate([[0],np.cumsum(sv)])
def npr(a,b):
    if b<a: return 0
    return int(pc[min(b,LIM)+1]-pc[max(a,0)])
def first_primes(a,b,k):
    i=int(np.searchsorted(primes,a)); out=[]
    while i<len(primes) and primes[i]<=b and len(out)<k: out.append(int(primes[i])); i+=1
    return out
# linear form (a,b) = a*x+b in x=q3
def interval_for(order,q1,q2,lo,hi):
    H=(0,1155); S=(0,2304); L,R=F(lo),F(hi)
    vals={0:(0,q1),1:(0,q2),2:(1,0)}
    def le(f):          # constraint f(x) <= 0
        nonlocal L,R
        a,b=f
        if a==0:
            if b>0: L,R=F(1),F(0)
        elif a>0: R=min(R,F(-b,a))
        else: L=max(L,F(-b,a))
    for idx in order:
        p=vals[idx]; sH=(S[0]-H[0],S[1]-H[1])
        le((S[0]-2*H[0],S[1]-2*H[1]+1))                 # S < 2H  (S-2H+1 <= 0)
        le((p[0]-sH[0],p[1]-sH[1]+5))                    # p <= sH-5
        le((H[0]-p[0]-sH[0],H[1]-p[1]-sH[1]+5))          # H <= p+sH-5
        le((2*p[0]-H[0]-sH[0],2*p[1]-H[1]-sH[1]+5))      # 2p <= H+sH-5
        if p[0]==1:   # multiply by q3: H constant here
            assert H[0]==0 and S[0]==0
            H=(H[1],0); S=(S[1],S[1])
        else:
            H=(H[0]*p[1],H[1]*p[1]); S=(S[0]*(p[1]+1),S[1]*(p[1]+1))
    if L>R: return None
    return (ceil(L),floor(R))
tot=0; covered=0; left=[]; pairs=0; pairs_left=0
for q1 in primes[primes<=1200]:
    q1=int(q1); H1=1155*q1; S1=2304*(q1+1)
    if S1>=2*H1: continue
    for q2 in primes[primes>q1]:
        q2=int(q2); H2=H1*q2; S2=S1*(q2+1)
        if S2>=2*H2: continue
        d2=2*H2-S2; q3max=(S2-1)//d2
        if q3max<=q2: break
        den=2310*q2-2304*(q2+1)
        if den<=0: continue
        q3min=max(q2+1,2304*(q2+1)//den+1)
        # also deleting q2 must leave 1155 q1 q3 deficient
        den1=2310*q1-2304*(q1+1); q3min=max(q3min,2304*(q1+1)//den1+1)
        if q3min>q3max: continue
        n=npr(q3min,q3max)
        if n==0: continue
        pairs+=1; tot+=n
        ivs=[iv for o in itertools.permutations(range(3)) if (iv:=interval_for(o,q1,q2,q3min,q3max))]
        ivs.sort(); merged=[]
        for a,b in ivs:
            if merged and a<=merged[-1][1]+1: merged[-1][1]=max(merged[-1][1],b)
            else: merged.append([a,b])
        c=sum(npr(a,b) for a,b in merged); covered+=c
        if c<n:
            pairs_left+=1
            gaps=[]; cur=q3min
            for a,b in merged:
                if a>cur: gaps.append((cur,a-1))
                cur=max(cur,b+1)
            if cur<=q3max: gaps.append((cur,q3max))
            for a,b in gaps:
                for q3 in first_primes(a,b,2): left.append((1155*q1*q2*q3,q1,q2,q3))
print("primitive abundant 1155*q1*q2*q3 (q3<=%d sieve):"%LIM, tot, "pairs", pairs)
print("covered by some lift order:", covered, " not covered:", tot-covered, " pairs with gaps:", pairs_left)
left.sort()
for N,q1,q2,q3 in left[:12]:
    E=2304*(q1+1)*(q2+1)*(q3+1)-2*N
    print("leftover N=1155*%d*%d*%d  E=%d"%(q1,q2,q3,E))
import pickle; pickle.dump(left,open("leftovers.pkl","wb"))
