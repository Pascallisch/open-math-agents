"""Uniform-in-height pieces for base H (trap, rank14): Terra tail t0, director U-form bound,
deficiency floor, and per-height threshold T_a above which the sum residue is a one-shot test."""
from seed import *
from gmpy2 import mpz, isqrt, gcd
ce=lambda x,y:(x+y-1)//y
for name,H,S in (("trap",H0,S0),("rank14",H14,S14)):
    A=104*S;B=105*H;d0=B-A;Bm=B
    r0=A//d0+1;h=d0*r0-A
    M=ce(8*A,d0)+ce(4*A*(r0+1),h)+2
    e=1
    while True:
        t0=mpz(10)**e
        if (t0-1)*d0>2*A and (t0-1)*h>2*A*(r0+1) and (t0-1)*d0>4*M*A*B and t0>628: break
        e+=1
    print(f"{name}: r0={r0} M={M} (M<d0 {M<d0}) Terra tail: no solution for t>=10^{e}, all a>=1")
    # director U-form at T
    for eT in range(10,120):
        T=mpz(10)**eT
        # U=A*T/(T-1) rational; use exact rationals via scaling
        from fractions import Fraction as F
        A_,B_=int(A),int(B); U=F(A_*int(T),int(T-1)); R=int(A//d0)+1; B=B_
        if not (U<B and (B-U)*R-U>0): continue
        if 'first' in dir() and first==name and eT<35: continue
        first=name
        rmax=int((2*U/(B-U)+F(1,2))//1); smax=int((U*(R+1)/((B-U)*R-U))//1)
        L=int(A)*(rmax+1)*(smax+1)+1
        Sig=rmax+smax
        # one-shot threshold per height: d >= T^a (B-U) > Sigma  (d=t^a(B-c), c<U)
        ths=[]
        for a in (1,2,3,4,5,6):
            ths.append(int(int(T)**a*(B-U)>Sig))
        print(f"  T=10^{eT}: rmax={rmax} smax={smax:.4e} Sigma={Sig:.4e} t<L={L:.4e} (log10 {len(str(L))-1}); one-shot(S<d) at t>=T for a=1..6: {ths}")
        if eT>=35: break
    # deficiency floor: d>0 requires t^a(d0 t-B)+A>0 ; for a>=1 need t>=B//d0 roughly
    B=Bm;tl=B//d0
    print(f"  B//d0={tl}; for t<=B//d0-1 and any a>=1: t^a(d0 t - B)+A <= t*(d0*t-B)+A <0 ? {(tl-1)*(d0*(tl-1)-B)+A<0}")
