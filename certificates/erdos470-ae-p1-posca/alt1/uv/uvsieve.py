"""Lemma UV: (u,v)-CRT enumeration. For a solution (q,R) in a box: u=q+R-1, v=qR, k=2Au-Dv in [1,kmax] (Lemma S/K2: k=qs-L(q)(R-1),
0<k<κ), and (u,v) mod m in S_m for every modulus m (q,R primes > m). Fix M = Π m (pairwise coprime) and a class (c1,c2) in S_M (CRT).
Write u=c1+M i, v=c2+M l. Then k = (2A c1 - D c2) + M(2A i - D l); with kmax < D M, l is unique given i and the condition is
   (α i + β) mod (DM) in [1,kmax],  α = 2AM mod DM,  β = (2A c1 - D c2) mod DM,
enumerated exactly by a Euclid-type recursion. Each hit gives u, k, v=(2Au-k)/D; q,R = roots of t^2-(u+1)t+v (exact isqrt);
then the exact equation is tested. Sound: every solution is enumerated (it lies in exactly one class and satisfies the window)."""
import numpy as np, sys, math
from math import isqrt, gcd
from uvsets import Sm
sys.setrecursionlimit(10000)
def cdiv(a,b): return -(-a//b)
def first(a,m,l,r):
    if l==0: return 0
    a%=m
    if a==0: return None
    k=cdiv(l,a)
    if a*k<=r: return k
    y=first(m%a,a,(a-r%a)%a,(a-l%a)%a)
    if y is None: return None
    return cdiv(m*y+l,a)
def enum_off(a,b,m,I0,I1,w1,w2):
    """all i in [I0,I1] with w1 <= (a i + b) % m <= w2, 0<=w1<=w2<m."""
    out=[]; i=I0
    while i<=I1:
        c=(a*i+b)%m; lo_=(w1-c)%m; hi_=(w2-c)%m
        if c>=w1 and c<=w2: out.append(i); i+=1; continue
        cands=[]
        if lo_<=hi_:
            y=first(a,m,lo_,hi_)
            if y is not None: cands.append(y)
        else:
            for (l2,h2) in [(0,hi_),(lo_,m-1)]:
                y=first(a,m,l2,h2)
                if y is not None: cands.append(y)
        if not cands: break
        i+=min(cands)
        if i>I1: break
        out.append(i); i+=1
    return out
def crt_pairs(A,s,d,a,c,mods):
    U=np.array([0],dtype=object); V=np.array([0],dtype=object); M=1
    Uc=np.array([0],dtype=np.int64); Vc=np.array([0],dtype=np.int64)
    for m in mods:
        code=Sm(A,s,d,a,c,m); u=code//m; v=code%m
        inv=pow(M,-1,m)
        # x ≡ X mod M, x ≡ u mod m -> X + M*((u - X)*inv mod m)
        nu=(Uc[:,None] + M*(((u[None,:]-Uc[:,None]%m)*inv)%m)).ravel()
        nv=(Vc[:,None] + M*(((v[None,:]-Vc[:,None]%m)*inv)%m)).ravel()
        Uc,Vc=nu,nv; M*=m
    return Uc,Vc,M
def F(A,s,a,c,d,q,R): return 2*A*q**a*R**c - s*sum(q**i for i in range(a+1))*sum(R**i for i in range(c+1)) - d
def uv_scan(A,s,D,a,c,d,U0,U1,kmax,mods,qlo=None,qhi=None,stats=None,kmin=1):
    Uc0,Vc0,M0=crt_pairs(A,s,d,a,c,mods[:-1]); mL=mods[-1]
    codeL=Sm(A,s,d,a,c,mL); M=M0*mL; invL=pow(M0,-1,mL)
    m=D*M; assert 0<=kmax-kmin<m   # window [kmin,kmax] for k=2Au-Dv; real problem: kmin=1 (Lemma S/K2)
    al=(2*A*M)%m; hits=[]; nh=0; ncl=0
    for cd in codeL.tolist():   # chunk classes by the last modulus (RAM)
      uL,vL=divmod(cd,mL)
      Uc=Uc0+M0*(((uL-Uc0%mL)*invL)%mL); Vc=Vc0+M0*(((vL-Vc0%mL)*invL)%mL); ncl+=len(Uc)
      for c1,c2 in zip(Uc.tolist(),Vc.tolist()):
          be=(2*A*c1-D*c2-kmin)%m
          I0=cdiv(U0-c1,M); I1=(U1-c1)//M
          if I1<I0: continue
          for i in enum_off(al,be,m,I0,I1,0,kmax-kmin):
              nh+=1
              u=c1+M*i; k=kmin+(2*A*u-D*c2-kmin)%m
              N=2*A*u-k
              if N%D: continue
              v=N//D; disc=(u+1)**2-4*v
              if disc<0: continue
              r=isqrt(disc)
              if r*r!=disc or (u+1-r)%2: continue
              t1=(u+1-r)//2; t2=u+1-t1
              for q,R in ((t1,t2),(t2,t1)):
                  if (qlo is None or qlo<=q<=qhi) and q>0 and R>0 and F(A,s,a,c,d,q,R)==0: hits.append((q,R))
    if stats is not None: stats.update(classes=ncl,M=M,window_hits=nh)
    return sorted(set(hits))
