# Weighted (2,2) true-shift step: an independent audit

Nonexistence I, 7 December 2026. The divisibility identity and the 7/3 observation are the director's. The 29/12 extension and the constants below are an independent check. This is a rational-crossing statement; no physical cofactor realization is asserted.

Let 0<A<B, gcd(A,B)=gcd(pq,B)=1, C>0, and let p<q be odd primes with

    Aσ(p^a q²)=B p^a q²+C,

both one-prime deletions strictly below B/A. Let X≥max(B,1). If a≤2 and C≤X^(29/12), then

    p^a q² < 128 X^(17/3).                                      (1)

Thus in particular the bound holds for X=max(B,C^(6/11)), and the physical true remainder C is retained throughout. The strict crossing and rational coprimality hypotheses are essential to this proof; there is no size scan.

Put D=B−A and λ=Dp−B. The existing crossing identities give p<2B; λ is nonzero; for λ>0, q<Bp; for λ<0, p^a<B and q<Bp^a. These results are in `linear-shift-crossing-audit-terra.md`. If λ<0, T=p^a q²<B²(p^a)^3<B^5. If λ>0 and a=1, T<p(Bp)^2<8B^5. Both satisfy (1). It remains to treat (a,b)=(2,2) and λ>0.

Suppose T=p²q²≥128X^(17/3). Since p<2B≤2X and q<Bp≤Xp,

    q>5 X^(11/6), p>3 X^(11/12),
    λ < Bp/q < (2/5)X^(1/6), D<2B/p < (2/3)X^(1/12).

Let L=λ(p+1)+D and u=Bp²−Lq. Since Bp²−Aσ(p²)=L, the exact equality and strict positivity give

    C=u(q+1)−L,  u>0,
    uq²=Aσ(p²)+C(q−1).                                           (2)

The output u is a positive integer. With Aσ(p²)<7X³, C≤X^(29/12) and the lower q bound,

    u < (7/25)X^(−2/3)+(1/5)X^(7/12) ≤ (12/25)X^(7/12) < (1/2)X^(7/12).    (3)

Set s=λ+D. Modulo L, λp≡−s. Hence

    L | λ³u+s²(Ds+λ²),                                           (4)

because u=Bp²−Lq and B=Dp−λ. The quantity in (4) is a positive integer. Divide it by L≥λp. Using (3),

    λ³u/L ≤ λ²u/p < (2/75)X^0.

Also s<(16/15)X^(1/6), Ds+λ²<(196/225)X^(1/3), so

    s²(Ds+λ²)/L < (256·196)/(225²·3) X^(−1/4) < 1/3.

The positive multiple in (4) is therefore strictly smaller than L, contradiction. This proves (1).

The numerical power 29/12 is the endpoint of this particular scaling estimate: C/q contributes X^(29/12−11/6)=X^(7/12) to u, which multiplied by λ²/p has exponent zero. The explicit constants still leave slack at equality. This does not assert optimality or a global weighted theorem for other exponent profiles. The earlier one-component estimate alone yields T=O(B²C²+B^5), insufficient for the desired exponent uniformly near C∼B²; the divisibility step exploits the exact true remainder instead.
