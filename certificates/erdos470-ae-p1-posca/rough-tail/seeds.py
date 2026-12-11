# Propagated deficient descendants of 315,1155,1365 under Thing 1's criterion (fresh r<=T-2, r!=T-4), m<=LIM.
import sys,time
from spf import SPF
from math import gcd
LIM=int(sys.argv[1]); MAXS=int(sys.argv[2])
P=SPF(LIM)
t0=time.time()
res={}
def holes(m):
    S=P.sigma(m); T=S-m
    B=1
    for x in P.divisors(m)[:-1]: B|=B<<x
    Z=(~B)&((1<<(T+1))-1); h=[]
    while Z:
        lb=Z&(-Z); h.append(lb.bit_length()-1); Z^=lb
    return S,T,h
for m0 in [315,1155,1365]:
    frontier=[m0]; seen={m0}
    while frontier:
        m=frontier.pop()
        S=P.sigma(m); T=S-m
        res[m]=m0
        for r in P.primes_upto(T-2):
            if r<3 or m % r == 0 or r == T-4: continue
            mp=m*r
            if mp>LIM or mp in seen: continue
            if P.sigma(mp) >= 2*mp: continue
            seen.add(mp); frontier.append(mp)
    print('base',m0,'cumulative',len(res),round(time.time()-t0,1),flush=True)
skipped=0
for m in sorted(res):
    S=P.sigma(m)
    if S>MAXS:
        skipped+=1
        print(m,P.factor(m),'base',res[m],'S',S,'bank skipped (S>MAXS)',flush=True); continue
    S,T,h=holes(m); D=2*m-S
    print(m,P.factor(m),'base',res[m],'S',S,'T',T,'D',D,'two_hole',h==[2,T-2],'nholes',len(h),'holes',h[:8],'8|S',S%8==0,'D=2gcd',D==2*gcd(m,S),flush=True)
print('count',len(res),'skipped',skipped,round(time.time()-t0,1))
