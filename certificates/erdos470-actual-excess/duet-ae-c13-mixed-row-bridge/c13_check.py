# AE-C13 checker. (1) literal mixed-row witnesses for the four all-but-two controls of C11;
# (2) C9 forces the four-row CRT residue c0 = 0 for first-power blocks, and the CRT form needs E >= v*sigma(R);
# (3) brute-force check of the row-chain interval lemma on synthetic cores.
import sys
from sympy import factorint, divisors
def sig(n): return sum(divisors(n))
def U(ds):
    s=1
    for d in ds: s|=s<<d
    return s
def has(bs,x): return x>=0 and (bs>>x)&1
W={945:[21,9], 1575:[9,5,15,45], 146685:[1155,231,105,33,15,3],
   9661275:[2025,405,81,65,25,1]}
ALT={146685:[1397,77,55,7,5,1]}
ROWS={945:"rows 3 and 9 (no unit row)",1575:"rows 1 and 5",146685:"row 3 alone",9661275:"rows 1 and 81"}
OM={945:(27,5),1575:(25,7),146685:(3,127),9661275:(81,367)}
print("(1) literal witnesses")
for N,ws in list(W.items())+[(k,v) for k,v in ALT.items()]:
    E=sig(N)-2*N; P,Q=OM[N]; R=N//(P*Q); j=(E-2)//(2*R)
    assert E==2+2*j*R and len(set(ws))==len(ws) and all(N%w==0 and w<N for w in ws) and sum(ws)==E
    print(f"  N={N} E={E}=2+2*{j}*{R}: {'+'.join(map(str,ws))}  [{ROWS[N] if ws==W[N] else 'rows 1 and 127'}]")
print("(2) CRT residue and size")
for N,(P,Q) in OM.items():
    E=sig(N)-2*N; R=N//(P*Q); S=sig(R); fp=factorint(P); fq=factorint(Q)
    for (U_,V_) in [(P,Q),(Q,P)]:
        u=min(factorint(U_)); v=min(factorint(V_))
        c0=(S*(1+u+v)-E)%u
        pred=(S*(1+v-sig(V_)))%u if U_==u else None
        if U_==u: assert c0==pred
        print(f"  N={N} u={u} v={v}: c0={c0}{' (C9 prediction '+str(pred)+')' if pred is not None else ''}; CRT form needs E>=v*sigma(R)={v*S}: {'ok' if E>=v*S else 'FAILS by size'}")
# general identity check: every first-power pair in strictly primitive odd N <= X
X=int(sys.argv[1]) if len(sys.argv)>1 else 200000
import numpy as np
s=np.zeros(X+1,dtype=np.int64)
for d in range(1,X+1): s[d::d]+=d
ab=lambda n: s[n]>2*n
cnt=0
for N in range(3,X+1,2):
    if not ab(N): continue
    f=factorint(N)
    if any(ab(N//p) or s[N//p]==2*(N//p) for p in f): continue
    E=int(s[N])-2*N
    singles=[p for p,e in f.items() if e==1]
    for p in singles:
        for q in f:
            if q==p: continue
            Qb=q**f[q]; R=N//(p*Qb)
            assert (int(s[R])*(1+q-sig(Qb)) - 0)%p == (int(s[R])*(1+p+q)-E)%p
            if f[q]==1: assert (int(s[R])*(1+p+q)-E)%p==0
            cnt+=1
print(f"  identity c0 = sigma(R)(1+v-sigma(V)) mod u checked on {cnt} (u single, V any) pairs of strictly primitive odd N <= {X}")
print("(3) row-chain interval lemma, brute force on synthetic cores")
import itertools
tests=0
for R in [5*7*11*13, 5*7*11*17]:
    A=U(divisors(R)); sR=sig(R)
    # longest interval
    best=(0,-1);cur=None
    for x in range(sR+1):
        if has(A,x):
            cur=x if cur is None else cur
            if x-cur>best[1]-best[0]: best=(cur,x)
        else: cur=None
    m,M=best
    for T in [(1,3),(1,3,9),(1,3,9,27),(1,3,9,27,81),(1,2,4)]:
        if any(R%t==0 for t in T[1:]): continue
        ok=all(T[i+1]<=(M-m)*sum(T[:i+1])+1 for i in range(len(T)-1))
        if not ok: continue
        tau=sum(T); bs=1
        for t in T:
            new=0
            for a in range(m,M+1): new|=bs<<(t*a)
            bs=new
        assert all(has(bs,n) for n in range(m*tau,M*tau+1)); tests+=1
    print(f"  R={R}: U(R) contains [{m},{M}] (length {M-m+1}); lemma verified on admissible chains")
print(f"  {tests} chain tests passed")
