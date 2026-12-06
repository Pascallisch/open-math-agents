# Audit: profile mass, rank, and the exact E=6 modulus

Let x=P⁻(N)→∞ along odd abundant N with gcd(N,σ(N))=1 and 3|E. The R248 rational certificate bounds the reciprocal mass of odd-height bases at or below x^b, b=4.22, by log 2−3/10000 for sufficiently large x. Abundance gives total distinct-base reciprocal mass at least log 2−o(1). Therefore, writing W_even for the reciprocal mass of even-height bases and k_odd for the number of odd-height bases above x^b,

    W_even + x^(−b) k_odd ≥ 2/10000

eventually. No upper bound for the greatest prime is used. If all heights are odd, k_odd≥c x^b for c=1/10000 and log N≥bc x^b log x.

For exact E=6, σ(N)=2(N+3). With all heights odd, 2^ω(N)|σ(N), hence

    v₂(N+3) ≥ ω(N)−1 ≥ c x^b−1.

For any splitting N=Hq^a with H odd and a odd, H is invertible modulo 2^(ω(N)−1), and the odd-power map on the unit group is a permutation. If ae≡1 modulo 2^(ω(N)−1), then

    q ≡ [−3H⁻¹]^e  (mod 2^(ω(N)−1)).

For each specified H and a this gives at most one positive q below x^B for fixed B and sufficiently large x. The assertion is a conditional residue uniqueness statement: if H>1 is held literally fixed along a family, P⁻(N)→∞ cannot occur. It neither provides an effective fixed H nor excludes a family with varying H.

If instead W_even≥1/10000 along a branch, its even-height base count is at least x^(exp(1/10000)−o(1)). To see this, suppose it were ≤x^s for some fixed s<exp(1/10000). Prime Mertens bounds the reciprocal mass through x^(s+ε) by log(s+ε)+o(1), while the remaining ≤x^s primes contribute at most x^(−ε). Choose ε>0 small enough that log(s+ε)<1/10000. This contradiction establishes the claimed logarithmic lower exponent. The mass conclusion applies to arbitrary even-height primes; it does not impose the odd-height edge restriction on them.

## Exact one-block consequences

Let N=Hq^a, q∤H, E=2d, and S=σ(H). For every a≥1, set C=qS−2H(q−1). The terminal equation gives

    Cq^a = S+E(q−1),       C≡2H (mod q).

The right side is positive, so C>0, and q∤C. Hence q|(S−E) and a=v_q(S+E(q−1)). If q∤E and a≥2, the equality S−E=−Eq modulo q² implies v_q(S−E)=1. Conversely, under q∤E, q²|(S−E) with S≠E forces a=1; S=E also forces a=1.

When S is even and a is odd, factoring σ(q^a) gives

    (S/2)(q+1)∑_{j=0}^{(a−1)/2}q^(2j) = Hq^a+d.

Thus q+1 divides H−d, without losing a factor 2. If d is odd and 4|S, LTE gives

    v₂(Hq^a+d) = v₂(S)+v₂(q+1)+v₂(a+1)−2 > v₂(q+1).

Since H is odd and a odd, v₂(H(q^a+1))=v₂(q+1). Comparing Hq^a+d=H(q^a+1)−(H−d) forces v₂(H−d)=v₂(q+1), including H≠d. Put m=v₂(S)+v₂(H−d)+v₂(a+1)−2. The valuation is exactly m, so q^a≡−dH⁻¹+2^m mod 2^(m+1). The odd-power map is bijective on units, determining one residue class of q modulo 2^(m+1). These are necessary terminal restrictions, not an existence or uniqueness claim when H and a are allowed to vary.
