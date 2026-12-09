"""Lemma U (residue enumeration).  k = qs - L(q)(R-1) and k' = Rs - L(R)(q-1) both satisfy (s ≡ 2A mod D)
   k ≡ k' ≡ 2A u (mod D),  u := q + R - 1,  and  t^2 - (u+1) t + (2Au - k)/D = 0 has roots {q,R} (same for k').
 Per box (q in [lo,hi], R in [Rlo,Rhi], 0<k<κ with κ = min(κ1,κ2) applied to the matching k or k'), if kmax := ceil(κ)-1 < D:
   every solution has u in [lo+Rlo-1, hi+Rhi-1] with r(u) := 2Au mod D in [1,kmax] and k (or k') = r(u).
   All such u are enumerated exactly (Euclid-type recursion `first`), each solved exactly."""
import sys; sys.path.insert(0,'.')
from boxk import box_one, boxes_gen, cdiv
from alt1 import S
from math import isqrt
sys.setrecursionlimit(10000)
def first(a,m,l,r):
    """min y>=0 with l <= (a*y) % m <= r  (0<=l<=r<m), or None."""
    if l==0: return 0
    a%=m
    if a==0: return None
    k=cdiv(l,a)
    if a*k<=r: return k
    y=first(m%a,a,(a-r%a)%a,(a-l%a)%a)
    if y is None: return None
    return cdiv(m*y+l,a)
def enum_u(a,m,U0,U1,w1,w2):
    """all u in [U0,U1] with w1 <= (a u) % m <= w2 (1<=w1<=w2<m)."""
    out=[]; u=U0
    while u<=U1:
        c=(a*u)%m; lo_=(w1-c)%m; hi_=(w2-c)%m
        cands=[]
        if lo_<=hi_: y=first(a,m,lo_,hi_); cands=[y] if y is not None else []
        else:
            for (l2,h2) in [(0,hi_),(lo_,m-1)]:
                y=first(a,m,l2,h2)
                if y is not None: cands.append(y)
        if not cands: break
        y=min(cands); u+=y
        if u>U1: break
        out.append(u); u+=1
    return out
def solve_box(A,s,D,es,eb,d,K,lo,hi,kmax_override=None):
    bx=box_one(A,s,D,es,eb,d,K,lo,hi)
    if len(bx)<7: return dict(status='empty')
    _,lo,hi,Rlo,Rhi,k1,k2=bx; kap=min(k1,k2)
    kmax=cdiv(kap.numerator,kap.denominator)-1 if kmax_override is None else kmax_override
    if kmax<1: return dict(status='closed',n=0,hits=[])
    sols=[]; U0=lo+Rlo-1; U1=hi+Rhi-1
    if kmax<D: us=[(u,(2*A*u)%D) for u in enum_u(2*A%D,D,U0,U1,1,kmax)]
    else:   # toy regime only: direct scan
        us=[(u,k) for u in range(U0,U1+1) for k in range((2*A*u)%D or D,kmax+1,D)]
    for u,k in us:
        N=2*A*u-k
        if N%D: continue
        disc=(u+1)**2-4*(N//D)
        if disc<0: continue
        r=isqrt(disc)
        if r*r!=disc or (u+1-r)%2: continue
        t1=(u+1-r)//2; t2=u+1-t1
        for q,R in [(t1,t2),(t2,t1)]:
            if lo<=q<=hi and Rlo<=R<=Rhi and 2*A*q**es*R**eb-s*S(q,es)*S(R,eb)==d: sols.append((q,R))
    return dict(status='enumerated',n=len(us),hits=sorted(set(sols)),kmax=kmax)
