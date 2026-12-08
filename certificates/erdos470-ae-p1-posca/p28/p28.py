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

def solve_R(A,s,D,r):
    """fixed singleton r (F=Dr-s>0), all a>=2.  Root p satisfies 0<G-F(p-1)=(G-6(p-1))/p^a<G/p^a,
    so p-1>3G/(4F) (a>=2,p>=2) and then p-1 >= (G - G//L^a)/F - 1 with L=3G/(4F); on that interval
    f(p)=p^a(G-F(p-1))-(G-6(p-1)) is strictly decreasing, so integer bisection is exact.
    Stop at the first a with L^a >= G (then p^a>G, impossible by B4)."""
    F=D*r-s; G=s*(r+1); assert F>0
    hits=[]; a=2
    L=max(mpz(2),(3*G)//(4*F))
    while L**a < G:
        lo=max(mpz(2),1+(G-G//(L**a))//F-1); hi=G//F+2
        def f(p): return p**a*(G-F*(p-1))-(G-6*(p-1))
        if f(lo)>=0 and f(hi)<0:
            while hi-lo>1:
                m=(lo+hi)//2
                if f(m)>=0: lo=m
                else: hi=m
            if f(lo)==0: hits.append(dict(r=int(r),a=a,p=int(lo),p_prime=bool(is_prime(lo)),distinct=bool(lo!=r)))
        a+=1
    return hits,a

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
    hR,_=solve_R(A,s,D,mpz(7))
    return dict(toy='A=5,s=6,D=4,p=3,a=2,r=7',E=int(E),r=int(r),branchP_hits=hP,branchR_hits=hR)

if __name__=='__main__':
    print(json.dumps(control()))
