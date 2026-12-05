"""Exact small search for countercontrols to a fixed-seed interval certificate."""
from itertools import combinations
from math import isqrt, prod
from collections import Counter

LIMIT=int(__import__("sys").argv[1]) if len(__import__("sys").argv)>1 else 400000
sp=[0]*(LIMIT+1)
sig=[0]*(LIMIT+1)
for x in range(1,LIMIT+1,2):
    for k in range(x,LIMIT+1,2*x):
        sig[k]+=x
        if x>1 and sp[k]==0:sp[k]=x

def primes_power(n):
    f=[]
    while n>1:
        p=sp[n];v=1
        while n%p==0:n//=p;v*=p
        f.append((p,v))
    return f

def divs(n):
    left=[x for x in range(1,isqrt(n)+1) if n%x==0]
    return left+[n//x for x in left[::-1] if x*x!=n]

def powerset(q):
    return (S for k in range(len(q)+1) for S in combinations(q,k))

def exam(n,fp):
    E=sig[n]-2*n
    proper=divs(n)[:-1]
    states=Counter()
    qc=[p for p,pa in fp]
    cs=sorted(prod(S) for S in powerset([pa for p,pa in fp]) if 0<len(S)<len(fp) and prod(S) not in qc)
    for C in cs:
        old=divs(C)[:-1]
        for V in powerset([p for p in qc if C%p]):
            coins=set(old)|set(V)
            u=sum(coins)
            bits=1
            for q in coins:bits|=bits<<q
            a=(((1<<(u//2+1))-1)&~bits).bit_length()
            if 2*a>u:states['no_center']+=1;continue
            if a>E:states['above_E']+=1;continue
            width=u-2*a+1
            for q in proper:
                if q in coins:continue
                if q>width:break
                width+=q
            else:
                if a<=E<=a+width-1:return True,states
            if a<=E<=a+width-1:states['partial_success']+=1
            else:states['below_E']+=1
    return states['partial_success']>0,states

prim=0;failed=[];no_full=[];near_hole=[]
for n in range(3,LIMIT+1,2):
    if sig[n]<=2*n:continue
    P=primes_power(n)
    if any(sig[n//p]>=2*(n//p) for p,_ in P):continue
    prim+=1
    ok,states=exam(n,P)
    if states['partial_success'] and sum(states.values()) and len(no_full)<12:
        no_full.append((n,sig[n]-2*n,dict(states)))
    E=sig[n]-2*n
    if E<100 and len(near_hole)<12:
        upto=E+10
        Y=1
        for d in divs(n)[:-1]:
            if d>upto:break
            Y=(Y | Y<<d)&((1<<(upto+1))-1)
        H=[x for x in range(E,upto+1) if not Y>>x&1]
        if H:near_hole.append((n,E,H))
    if not ok:
        bits=1
        for q in divs(n)[:-1]:bits|=bits<<q
        assert bits>>(sig[n]-2*n)&1
        failed.append((n,sig[n]-2*n,P,dict(states)))
print('limit',LIMIT,'strictly primitive abundant',prim,'first failed seed controls',failed[:12])
print('total no interval certificate at actual E',len(failed))
print('first cases encountering a partial certificate',no_full)
print('low holes at or above actual E',near_hole)
