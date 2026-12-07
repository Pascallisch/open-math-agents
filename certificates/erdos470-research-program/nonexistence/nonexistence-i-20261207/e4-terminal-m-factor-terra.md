# Square-terminal E=4: complementary Pell factor and prime support

Terra Nonexistence I, 7 December 2026. These necessary conditions apply to Team Existence's odd, 3-free square-prefix E=4 singleton-terminal lane `existence/e942-20261207/terra-e4-square-terminal.md`, independently audited in `e4-square-terminal-independent-audit-terra.md`. They do not exclude the lane at arbitrary rank or address other E=4 forms. Independent review pending. The exact finite saturation arithmetic is checked separately below; no candidate search was performed.

Let H=z² be odd and 3-free, D=2H−σ(H)>0, and let a fresh prime t satisfy E(Ht)=4. The audited terminal inverse says

    H−2=Dm,       m=(t+1)/2,
    t≡1 or13 (mod48),       D≡17 or23 (mod24).

Here m is odd, m≡1 mod6 and gcd(m,H)=1. Every prime ℓ|m satisfies z²≡2 modℓ; hence (2/ℓ)=1 and ℓ≡1 or7 mod8. In particular, every odd prime dividing t+1 is 1 or7 mod8. For example t=109 passes the coarse t≡13 mod48 condition but is impossible here because m=55 has the forbidden factor 5. Since m≡1 mod3, the total multiplicity in m of prime factors ≡2 mod3 is even. These restrictions involve the complementary factor m as well as D, with no bound on the rank of H.

Because prime t≡1 mod12, t≥13, m≥7. The exact equality gives

    I(H)=2−D/H ≥ 13/7+2/(7H).                           (1)

If H has at most five distinct prime bases, its 3-free square support gives

    I(H)<(5/4)(7/6)(11/10)(13/12)(17/16)
        =17017/9216 <13/7,

contradicting (1). Thus ω(H)≥6 before the next refinement. Suppose ω(H)=6. Its saturated index is at most U=323323/165888<2, the product for the six smallest available bases 5,7,11,13,17,19. The exact terminal equation gives I(H)>2t/(t+1); hence

    t < U/(2−U)=323323/8453<39.

Combined with t≡1 or13 mod48 and t prime, this forces t=13.

But t=13 means m=7, so 7∤H, and freshness also gives 13∤H. If ω(H)≤9, the saturated index is bounded by the product over the nine smallest eligible 3-free bases other than 7 and 13:

    (5/4)(11/10)(17/16)(19/18)(23/22)(29/28)
       ·(31/30)(37/36)(41/40)
       =10131543907/5573836800 <13/7.

This contradicts (1). Consequently **ω(H)≥7** in the whole lane, and t=13 actually requires **ω(H)≥10**. Since a prime t≡1 or13 mod48 has no value strictly between 13 and 61 (49 is composite), any candidate with ω(H)≤9 has t≥61. The fresh t adds a distinct base to N, so ω(N)≥8 within this lane. All height exponents of H remain arbitrary even positive integers; the saturation bounds do not assume squarefreeness of z.

The finite control `check-e4-terminal-m-factor-terra.py` verifies the prime lists and rational comparisons. It is not a search for H and does not establish the divisibility D|(H−2), primality of an unknown terminal, or nonexistence at rank ≥7.
