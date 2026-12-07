# Two integer remainders in the positive-L terminal case

Terra, 2026-12-07. This is an exact inverse/height filter for the 157 construction, not an existence result or a new blanket gap bound. It does not repeat the baseline proof of t^(a−1)<C²+C+157. The planted arithmetic control at the end is explicitly not a physical 104/105 core.

Suppose the genuine construction Q=Ht^a r s has distinct fresh odd primes t,r,s, and

    104σ(Q)=105Q+157.

Put A=104σ(H), B=105H, W=t^a, Z=σ(t^a), C=A(r+1), and

    L=Br(t−1)−Ct >0,
    d=Ct−Ls,             h=BrW−CZ.

The exact equation is CZ(s+1)−BrWs=157. For the physical construction C Z>157, so h>0. Also d>0: multiplying the equation by t−1 gives

    d W=C(s+1)+157(t−1)>0.                                    (1)

The terminal-prime rearrangement is

    s h=C Z−157,      (t−1)h=LW+C.                            (2)

Eliminating s between (1) and (2) gives the exact **two-remainder factorization**

    d h = CBr+157L =: Θ.                                      (3)

In addition,

    d≡Ct (mod L),        (t−1)h≡C (mod L).                   (4)

Thus for fixed actual H,r,t, every possible height and terminal prime comes from a factor pair of the single explicit positive integer Θ: for each h|Θ put d=Θ/h and test both congruences, the exact-power condition ((t−1)h−C)/L=t^a for a≥1, and the terminal condition s=(Ct−d)/L a distinct allowed prime. With these equations the original equality is recovered algebraically. This is a finite factor-pair reduction for each fixed t, not a bound on t or a substitute for a primality test.

For the original E942 support, 157∤Q. The exact equation then implies 157∤σ(Q), and since C is 104 times an actual divisor-sum factor, 157∤C. The exact equation also implies gcd(C,Br)|157, hence

    gcd(C,Br)=1.                                               (5)

Under the original global gcd(Q,σ(Q))=1 and fresh-base conditions, gcd(C,trs)=1 and gcd(Br,t)=1. Consequently h is odd and gcd(h,Ct)=1; d is even and gcd(d,ts)=1. The factorization therefore allocates every C-supported prime power of Θ wholly to d. In particular

    gcd(d,C)=gcd(L,C)=gcd(t−1,C)=:g≥2.                        (6)

The inequality g≥2 uses physical C even and t odd. In fact C is divisible by 16 in this construction, while L is even; no unsupported claim that v₂(d)=v₂(t−1) is made in the cancellation case.

Combining (2)–(3) with d≥g yields the sharper *conditional* height bound

    t^(a−1) < Θ/(gL) = (CBr+157L)/(gL).                       (7)

This retains the actual L and its forced common factor rather than replacing them with 1. Furthermore (1) divided by g gives the independent power-residue filter

    (d/g)t^a ≡ 157(t−1)/g (mod C/g),                          (8)

whose coefficient is invertible modulo C/g by (6). It can reject candidate factor pairs or allowable exponent residues, but its strength depends on the concrete fixed core and no uniform exclusion is claimed. These filters use the physical coprimalities; without them equations (1)–(4) remain true but (5)–(8) need not.

## Planted rational arithmetic control

Take A=1557, B=2407, t=5, a=2, r=7, s=11. All three bases are prime and

    A σ(5²)(7+1)(11+1)−B·5²·7·11=157.

Here C=12456, L=5116, d=6004, h=35089, Θ=210674356 and g=4; d h=Θ, gcd(h,Ct)=gcd(d,ts)=1, and (7)–(8) hold. This is a planted rational-coefficient control: A is not 104σ(H), B is not 105H, and these bases violate the actual 157 input support. It verifies signs and integrality only; it is not a construction solution or odd weird candidate. `positive-L-remainders-check.py` reproduces the arithmetic exactly.
