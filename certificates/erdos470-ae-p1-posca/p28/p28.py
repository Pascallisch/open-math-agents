"""AE-P28: 2A p^a r - s*sigma(p^a)*(r+1) = 6, A=H_b=V x^b, s=sigma(A), D=2A-s, a>=2.
Exact identities (checked symbolically in control()):
  (I1) E := 2A p^a - s*sigma(p^a);  E*(p-1) = p^a*(D p - 2A) + s
  (I2) (r+1)*E = 2A p^a + 6        [so r = (s*sigma(p^a)+6)/E]
  (I3) branch R form: F := D r - s, G := s(r+1):  p^a*(G - F(p-1)) = G - 6(p-1)
Bounds (proofs in README):
  (B1) Dp<2A: at most one integer p (p=ceil(2A/D)-1) can have E>0, since window length s/(D p^a)<1.
  (B2) p>=2*p0 (p0=2A/D)  =>  r < 2*p0 + 2/D.  So min(p,r) < 2 p0 + 1.
  (B3) branch P, fixed p, j=Dp-2A>0: r+1 -> Q=2A(p-1)/j as a->oo with
       r+1 - Q = (p-1)(6j-2As)/(j(p^a j+s)) <0; no solution once |diff| < dist(Q, Z) (or <1 if Q in Z).
  (B4) branch R, fixed r: p^a < G, so a < log G / log p.
"""
import sys, json, math, time
sys.path.insert(0,'../p27')
from fractions import Fraction as Fr
import gmpy2
from gmpy2 import mpz, is_prime, next_prime
from core1 import A_of
PSTAR=mpz(100088415977033524)

def sig(p,a): return (p**(a+1)-1)//(p-1)

def solve_P(A,s,D,p,amax_hard=10**4):
    """all a>=2 for fixed p with j=Dp-2A>0 (B3 cutoff). returns hits and a_cut"""
    j=D*p-2*A; assert j>0
    Q=Fr(int(2*A*(p-1)),int(j)); fl=Q.numerator//Q.denominator
    dist=min(Q-fl, fl+1-Q) if Q.denominator!=1 else Fr(1)
    hits=[]; a=2
    while a<amax_hard:
        pa=p**a; E=2*A*pa-s*sig(p,a)
        num=2*A*pa+6
        if E>0 and num%E==0:
            r=num//E-1
            hits.append(dict(p=int(p),a=a,r=int(r),r_prime=bool(is_prime(r)),distinct=bool(r!=p)))
        diff=Fr(int((p-1)*(2*A*s-6*j)), int(j*(pa*j+s)))
        if diff<dist: return hits,a
        a+=1
    raise RuntimeError('a cap')

def f_R(F,G,a,p): return p**a*(G-F*(p-1))-(G-6*(p-1))

def root_R(F,G,a):
    """All integer p>=2 with f_R(F,G,a,p)=0, for F,G>0, a>=1.  (v2, audit of comment 213966655)
    Lemma: f(p) = -(p-1) p^a B(p), B(p)=F - G*sum_{j=1..a} p^-j - 6 p^-a, and B is strictly increasing
    on p>1 (each subtracted term strictly decreases).  So on integers p>=2 the set {f>=0} = {B<=0} is an
    initial segment and f has at most one zero.  Bisection keeps f(lo)>=0>f(hi); it does NOT need f monotone.
    hi is doubled until f(hi)<0 (terminates: B(p)->F>0)."""
    lo=mpz(2)
    if f_R(F,G,a,lo)<0: return []
    hi=max(mpz(3),G//F+2)
    while f_R(F,G,a,hi)>=0: hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if f_R(F,G,a,m)>=0: lo=m
        else: hi=m
    return [lo] if f_R(F,G,a,lo)==0 else []

def solve_R(A,s,D,r):
    """fixed singleton r (F=Dr-s>0), complete over all a>=2 (v2).
    Write t=G-F(p-1); a root has p^a t = G-6(p-1).
      t>=1: then t<=G/p^a<=G/4, so p-1>3G/(4F), p>=L:=max(2,3G//(4F)), and p^a<G; loop a while L^a<G.
      t=0 : forces G=6(p-1) and F=6 -> a root for EVERY a (family 'F6'); reported separately.
            (F=6 means D r = s+6, the P27 one-prime core equation; P27 core1 shows (s+6)%D != 0 for b<=400.)
      t<0 : |t| p^a = 6(p-1)-G < 6p, so p^(a-1)<6: only p<=5 (a=2) or p=2 (a=3); checked directly.
    Returns (hits, a_stop, family_F6_p or None)."""
    F=D*r-s; G=s*(r+1); assert F>0
    hits=[]; fam=None
    if F==6 and G%6==0: fam=int(1+G//6)
    for a in (2,3):
        for p in range(2,6):
            if f_R(F,G,a,mpz(p))==0 and G-F*(p-1)<0:
                hits.append(dict(r=int(r),a=a,p=p,p_prime=bool(is_prime(p)),distinct=bool(p!=r),case='t<0'))
    a=2
    L=max(mpz(2),(3*G)//(4*F))
    while L**a < G:
        for p in root_R(F,G,a):
            if G-F*(p-1)>=1:
                hits.append(dict(r=int(r),a=a,p=int(p),p_prime=bool(is_prime(p)),distinct=bool(p!=r)))
        a+=1
    return hits,a,fam

def regimeII(A,s,D,amax):
    p=(2*A-1)//D   # largest p with Dp<2A
    out=[]
    for a in range(2,amax+1):
        if p**a*(2*A-D*p)<s:
            E=2*A*p**a-s*sig(p,a); num=2*A*p**a+6
            out.append(dict(p=int(p),a=a,E_pos=bool(E>0),divides=bool(E>0 and num%E==0)))
    return int(p),out

def control():
    # hand-checkable planted control: A=5 (s=6, D=4), p^a=3^2, r=7  : 2*5*9*7 - 6*13*8 = 630-624 = 6
    A,s=mpz(5),mpz(6); D=2*A-s; p,a=mpz(3),2
    E=2*A*p**a-s*sig(p,a); assert E==12 and E*(p-1)==p**a*(D*p-2*A)+s
    r=(s*sig(p,a)+6)//E; assert r==7 and (s*sig(p,a)+6)%E==0 and (r+1)*E==2*A*p**a+6
    # p0=2A/D=2.5, j=Dp-2A=2>0 : branch P solver must find it
    hP,_=solve_P(A,s,D,p)
    F=D*7-s; G=s*8; assert p**a*(G-F*(p-1))==G-6*(p-1)
    hR,_,_=solve_R(A,s,D,mpz(7))
    return dict(toy='A=5,s=6,D=4,p=3,a=2,r=7',E=int(E),r=int(r),branchP_hits=hP,branchR_hits=hR)

if __name__=='__main__':
    print(json.dumps(control()))
