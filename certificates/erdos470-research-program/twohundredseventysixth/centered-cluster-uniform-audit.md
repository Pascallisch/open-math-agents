# Audit: rank-uniform centered cluster variance

For the R275 cluster put η_i=1_{e_i≥2}, μ=k⁻¹∑(t_i−η_i), y=q+μ, v_i=t_i−η_i−μ, V=∑v_i², and m=#{i:e_i=2}. For q≥C(T+1), an absolute geometric-tail bound, independent of exponent heights, gives each index factor as

    1+1/y−v_i/y²+(v_i²−1_{e_i=2})/y³
      +O((1+|v_i|)³/y⁴).

Since ∑v_i=0 and |v_i|≤T+1, summing logarithms gives

    log(F/L)=k/y−k/(2y²)+(V+k/3−m)/y³
                 +O((T+1)(V+k)/y⁴).

Here k≤T/2+1, so k/y is uniformly small once C is chosen. Exponentiating gives

    G/L=k/y+binom(k,2)/y²+[V−m+binom(k,3)]/y³
        +O(((T+k+1)(V+k)+k⁴)/y⁴).

The k⁴ term and the cross terms are essential for uniformity as k grows. The centered R275 coefficient is

    D=kV−km−k²(k²−1)/12.

The ordered distinct odd-base gaps yield V≥k³/8 and D≥kV/8 for k≥3. In particular, for k≥4 use V≥(k−1)(2k²−2k−1)/6; for k=3 use the 14/3 or 8 lower bound according to the exponent-bit pattern. These estimates, along with k≤T/2+1, absorb all exponential remainder terms and yield

    J/L=[−D+O(kV(T+1)/y)]/y²,
    G/L≍k/y,       |J|/G≍V/q,

uniformly once q≥C′(T+1) for an absolute C′. Constants here do not depend on k, the exponent heights, or the unmarked cofactor rank.

For positive d and signed exact E, the exact divisibility G(q)|(dJ(q)+k²E) now gives the claimed alternatives. If |E| is less than a sufficiently small absolute multiple of d(V/k)L/q², the dividend is nonzero and q≪dV; otherwise

    q≪[k|E|/(dV)]^(1/(B−2)).

The region q=O(T+1) is absorbed by q≪dV, since V≥(T−1)²/2. When E≤0 the two terms in the dividend have the same sign, giving directly

    q≪max{dV,(k|E|)^(1/(B−1))}.

For fixed positive E, the large-q noncancellation branch gives d≫q/V, and σ(H)=(dL+E)/G≫dq/k; hence N=HL≫q^(B+2)/(kV). If q=O(T+1), the same scale follows from N≥L≥q^B; if the cancellation branch occurs, q is bounded in terms of fixed E because V≫k³ and B≥k≥3. These are necessary size estimates, with no bound on the unmarked cofactor rank or claim of nonexistence.
