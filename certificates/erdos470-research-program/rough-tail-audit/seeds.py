"""POSCA-07: enumerate odd m <= N divisible by 105 with structural constraints, test the exact two-hole bank.
Filters (necessary by the inherited/Dot structural facts, each re-proved in the audit):
 105|m, 25 !| m, 49 !| m, m deficient, one of 9,11,13 | m.  Optional --noforced disables 25,49 filters (cross-check).
Bank: bitset over [0,T]; holes = zero bits. two-hole <=> holes == [2, T-2]."""
import numpy as np, sys, time
from math import gcd
N=int(sys.argv[1]); noforced = '--noforced' in sys.argv
t0=time.time()
s=np.zeros(N+1,dtype=np.int64)
for d in range(1,N+1,2):
    s[d::2*d]+=d
def divs(n):
    ds=[];i=1
    while i*i<=n:
        if n%i==0:
            ds.append(i)
            if i*i!=n: ds.append(n//i)
        i+=1
    return sorted(ds)
def omega(n):
    c=0;d=2
    while d*d<=n:
        if n%d==0:
            c+=1
            while n%d==0: n//=d
        d+=1
    return c+(n>1)
cnt=0; hits=[]
for m in range(105,N+1,210):
    S=int(s[m]); 
    if S>=2*m: continue
    if not noforced and (m%25==0 or m%49==0): continue
    if not (m%9==0 or m%11==0 or m%13==0): continue
    T=S-m; D=2*m-S; cnt+=1
    B=1
    for x in divs(m)[:-1]: B|=B<<x
    Z=(~B)&((1<<(T+1))-1)
    h=[]
    while Z and len(h)<12:
        lb=Z&(-Z); h.append(lb.bit_length()-1); Z^=lb
    if h==[2,T-2]:
        hits.append(m)
        print(m, factor_str :=" ".join(f"{p}^{a}" if a>1 else f"{p}" for p,a in __import__('nt').factor(m).items()), 'bases',omega(m),'S',S,'T',T,'D',D,'Dmod12',D%12,'gcd(m,S)',gcd(m,S),'gcd(D,S)',gcd(D,S),'8|S',S%8==0,'48|S',S%48==0, flush=True)
print('candidates tested',cnt,'two-hole seeds found',len(hits),'elapsed %.1fs'%(time.time()-t0),'maxrss', __import__('resource').getrusage(__import__('resource').RUSAGE_SELF).ru_maxrss//1024,'MB')
