# Sparse physical prefix: a square and a larger singleton

Internal existence reduction, 7 December 2026. The sparse physical prefix and threshold certificates are from the director and Terra Nonexistence I; the cofactor floors are from the director's elimination independently checked in `terra-sparse-excess-terminal-review.md`. This note gives a joint product bound and exact residual tests. The director's later hybrid split is audited at the end; neither arm is enumerated here. No E942 witness or Dot approval is claimed.

Put H=Vx, x=88494327859513, and consider the actual odd N=Vx^b r²s, b≥1, with fresh odd primes r<s and actual excess E∈{630,942}. Let K=Vx^b, A=σ(K), d=2K−A and T=2K/d. The earlier certificates give

    T<U=100088415978312721,
    1/2 < T−floor(T) < 3/5,

with floor(T_1)=100088415977033525 divisible by 25 and floor(T_b)=U−1 even for b≥2. These hold at every b by the rational endpoint and monotonicity checks in the replay.

Since A>942, the actual positive excess forces K r² strictly deficient; otherwise E≥Aσ(r²)>942. Thus r²>(T−1)(r+1), hence r>T−1. The floor is composite, so the prime r≥floor(T)+1 and therefore

    r−T > 2/5.                                        (1)

Using I(K)<2(1−1/U), I(r²)<r/(r−1) and s>r gives U/(U−1)<(r+1)/(r−1), hence r<2U−1.

The exact excess equation rearranges to

    s=[A(r²+r+1)−E]/[d r²−A(r+1)].                  (2)

The denominator is positive. Jointly, rather than multiplying independent maxima,

    r²s < U·r²(r+1)/(r−T).

The function on the right without U is strictly convex for r>T: it equals

    r²+(T+1)r+T(T+1)+T²(T+1)/(r−T).

On the enclosing interval [T+2/5,2U], its maximum occurs at an endpoint. The left endpoint is <(5/2)(U+2)^3 and the right is ≤8U²+4U; the replay checks that their maximum times U is <3U⁴. Thus

    L=r²s < 3U⁴.                                      (3)

The all-height lower-floor argument can now be replayed at this larger threshold. For b≥9, G_b=σ(x^b)≥G_9>2V·3U⁴+xE, while G_b divides the positive integer 2VL+xE, so no solution exists. For b=2,...,8, exact gcd/least-residue calculations for 2Vx^bL≡−E mod σ(Vx^b) either make the congruence insoluble or put its least nonnegative solution beyond 3U⁴. Consequently b=1 is the only remaining height for both E values. The least b=1 residues C_E are below 3U⁴, so the cofactor floor alone does not exclude this remaining case.

Set

    P=σ(H)/6=2447644153352891475233463062970567956522299752643055134441472.

For each E, the previous review gives its least residue C_E and gcd(C_E,P)=1. Any b=1 solution must have

    L=C_E+kP=r²s,    0≤k≤123000885.                  (4)

No k interval was traversed. Since r is a large fresh prime and gcd(C_E,P)=1, gcd(r,P)=1, and (4) gives k≡−C_E P^(−1) mod r². As r²>123000885, at most one k in the range is possible per r. The even stronger physical condition gcd(L,105)=1 leaves exactly 56,228,977 possible k for E=630 and 56,228,976 for E=942, counted from 48 of 105 classes. For any proposed candidate, additional exact output checks are

    r²+r+1 | 2Hs+rE,     s+1 | 2Hr²−E,

and the true original excess equation must still be verified. The first identity uses r³≡1 mod r²+r+1. These are necessary filters, not a prime-factor certificate.

## Director's subsequent hybrid split: checked, not run

The director observed that b=1 can be cut at r−floor(T_1)=10000. The near arm consists of the 10000 integer positions from floor(T_1)+1 through +10000 and tests the exact quotient in (2). In the far arm r−T_1>10000; since r<2U−1, the joint bound gives 10000L<8U⁴. With (4), exact arithmetic gives 0≤k≤32799 for either shift.

For a far-arm k put J=(2HL+E)/σ(H), which is integral by (4). If L=r²s, the exact equation is equivalent to

    r²+r+1+L/r+L/r²=J−L.

This left side is strictly decreasing for 0<r<2U: C_630>16U³+4U² implies L/r²>2r+1, already making its derivative negative. An exact integer binary search can isolate at most one r per k by the sign of

    r⁴+r³+[1−(J−L)]r²+Lr+L.

Every surviving integer still needs r²|L, s=L/r² prime and larger than r, physical freshness, and the literal excess equality. The near and far arms are complete and disjoint. The companion script checks the cut constants, monotonicity bound and a planted quartic identity but does not run either finite arm; its completion remains the director's computation.
