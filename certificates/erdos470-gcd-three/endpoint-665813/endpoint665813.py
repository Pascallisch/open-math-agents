"""Independent replay (Claude Duet) of the p1 = 665813 endpoint of the
584-prime, excess-665286 equation  A*prod(p+1) - B*prod(p) = C.
Pure Python, no GMP. Meet-in-the-middle on swap patterns, matched mod 2^64.
usage: python3 -I endpoint665813.py [--control]"""
import sys
from math import gcd
from itertools import combinations
A,B,C,K,HI,SCALE=147665553408,147793734935,110881,584,1201303,10**12
M=1<<64
def eligible():
    s=bytearray([1])*(HI+1); s[0]=s[1]=0
    for p in range(2,int(HI**.5)+1):
        if s[p]: s[p*p::p]=bytearray(len(range(p*p,HI+1,p)))
    return [p for p in range(665311,HI+1,2) if s[p] and gcd(p+1,B)==1]
ps=eligible(); assert len(ps)==21945
q=665813; assert q in ps
rest=[p for p in ps if p>q]; assert rest[0]==665843
S0=rest[:K-1]; v=S0[-1]
n=A*(q+1); d=B*q
for p in S0: n*=p+1; d*=p
assert n>d
budget=(SCALE*(n-d)-1)//d
w=lambda p: SCALE*abs(p-v)//(min(p,v)*(max(p,v)+1))
holes=[(w(p),p) for p in reversed(S0) if w(p)<=budget]
extras=[(w(p),p) for p in rest[K-1:] if w(p)<=budget]
# 2^64 | A*prod(p+1) is proved upstream (2^834); recheck the reference has it.
U0=A*(q+1)
for p in S0: U0*=p+1
assert U0%M==0
t0=1
for p in S0: t0=t0*p%M
target=(-C)*pow(B*q*t0,-1,M)%M      # need prod(E)/prod(H) == target (mod 2^64)
control='--control' in sys.argv
if control:   # plant one swap: drop the pivot-adjacent hole, add the first extra
    hp,ep=holes[1][1],extras[0][1]; assert holes[1][0]+extras[0][0]<=budget
    target=ep*pow(hp,-1,M)%M
def subsets(items,k,cap):
    out={}
    def rec(i,k,c,prod):
        if k==0:
            if prod not in out or out[prod]>c: out[prod]=c
            return
        for j in range(i,len(items)-k+1):
            cj=c+items[j][0]
            if cj>cap: continue
            rec(j+1,k-1,cj,prod*items[j][1]%M)
    rec(0,k,0,1); return out
hits=[]; pairs=0
for h in range(0,min(len(holes),len(extras))+1):
    mh=sum(sorted(c for c,_ in holes)[:h]); me=sum(sorted(c for c,_ in extras)[:h])
    if mh+me>budget: break
    E=subsets(extras,h,budget-mh); H=subsets(holes,h,budget-me)
    for ph,ch in H.items():
        need=target*ph%M
        ce=E.get(need)
        if ce is not None and ce+ch<=budget: hits.append((h,ph,ce+ch))
    pairs+=len(H)*len(E)
    print(f"h={h} hole-products={len(H)} extra-products={len(E)}")
print(f"first {q} reference {S0[0]}..{v} budget {budget} holes {len(holes)} extras {len(extras)} modular hits {len(hits)}")
if control:
    assert any(h==1 for h,_,_ in hits), "lost planted control"
    print("planted one-swap control recovered")
elif hits:
    open("ALERT-665813.txt","w").write(repr(hits)); sys.exit("ALERT: inspect modular hit")
