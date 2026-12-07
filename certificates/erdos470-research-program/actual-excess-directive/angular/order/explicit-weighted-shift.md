# Explicit constants for the weighted true-shift bound

Under the exact hypotheses of [the weighted theorem](weighted-true-shift.md) put

    X=max(2^360, B, C^(3/7)).

Then T=pᵃqᵇ < 4096 X^(17/3). Equivalently an integer verifier can check

    T^21 < 2^252 max(2^42840,B^119,C^51).

The absolute floor matters only for small normalized inputs. The earlier [explicit sixth-power bound](two-block-true-shift-powers.md) is also available at those inputs. The following constants make explicit the preceding manuscript's inequalities. X is real, all the congruences are between integers, and K=4096.

### Estimates before the exceptional profiles

For λ<0, P<B, q<B² and R≤(3/2)B²+CB² give T<(3/2+C)B³. For λ>0 use q<Bp<2B². The T<3Cpq branch is below 12CB³. For R<3Ap use P<(9B²/2+C)p to give T<66X^(16/3). Otherwise P<3Aq and R<(9B²/2+C)q. At b≥3 this gives T<3B(9B²/2+C)²<91X^(17/3). For b=1 or for b=2,a=1 one gets respectively 12B⁵ and 8B⁵ as bounds. For b=2,a≥5, p⁴<3B² gives T<7B^(11/2). In each case T<K X^(17/3).

Suppose now T≥K X^(17/3).

### (2,2)

We have p>X^(11/12), q>32X^(11/6), D<2X^(1/12), λ<2X^(1/6). With the integer L,u and s of the weighted theorem, u=Aσ(p²)/q²+C(q−1)/q²<7X^(1/2). Thus

    [λ³u+s²(Ds+λ²)]/L < 28X^(−1/12)+192X^(−1/4)<1.

The numerator is a positive multiple of L. This case is impossible.

### (3,2)

Here p>X^(11/15), q>8X^(4/3); the exact J identity gives J<4X^(8/15). Using D<2X/p, λ<Xp/q, the bounds for the exact cubic remainders are

    0<H₀/p³<8X^(−1/5)+4X^(−1/15)+8X^(−2/3)<1/2,
    0<λU/p³<1/16+X^(−1/15)<1/2.

Their difference is an integer, hence zero. Thing 2's exact C>2B³ resonance inequality then contradicts C≤X^(7/3), since T<32B⁷ forces B³>X^(17/7).

### (4,2)

We have X^(11/18)<p<2X^(2/3) and q>16X^(3/2). Consequently D<2X^(7/18), λ<2X^(1/6), J<4X^(1/6), U<34X^(3/2). In the expansion H₀=2D(D+λ)p²+c₁p+c₀, the coefficients satisfy |c₁|≤28X^(7/9), |c₀|≤24X^(7/9). Write e=D²−λJp. Then

    |e−2D²/p| < δ = 4X^(−1/9)+52X^(−4/9)+68X^(−1/6).

Indeed 2Dλ/p<4X²/(pq), and the other terms are bounded by |c₁|/p²+|c₀|/p³+λU/p³. Also |e|<8X^(1/6)+δ. For X≥2^360 we have δ<1, and |e−2λJ|<δ+18X^(−4/9)<1. Thus e=2λJ. As in the preceding proof,

    λU=2Dλp²+4λJp²+c₁p+c₀.

Since D>√(p/3), λ≥1, the last two terms together have absolute value below 91X^(−5/36) Dλp², smaller than Dλp². Therefore U>Dp². Yet U/(Dp²)<59X^(−1/36)<1. This excludes the last case.

### A directly testable cofactor condition

Let N=mPR be strictly primitive odd abundant and set g=gcd(σ(m),2m). If E³g⁴≤(2m)⁷, at least one of the two strict inequalities holds:

    PR < 2^2052,             2^53 m^20 > g^17 N³.

Indeed C=E/g≤B^(7/3), B=2m/g, and raising the B-dominated bound to the third power gives the second inequality. Whenever it is the fixed floor that dominates, 4096·(2^360)^(17/3)=2^2052. A least odd weird N is covered.

For any exact construction solution Q=MPR with 104σ(Q)=105Q+157 and the stated support hypotheses, use g=gcd(104σ(M),105M), B=105M/g, C=157/g. Here g|157, so B is a positive multiple of 105 and the B-dominance condition always holds. The corresponding required alternative is

    PR < 2^2052,             2^36 ·105^17 M^20 > g^17 Q³.

This filter applies to any two full blocks, with no cap on the number of other primes. It controls a moving complementary factor without enumerating its support. It supplies no bound on Q independent of M.
