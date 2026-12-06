# Audit: cluster variance and deficiency

Fix k≥3 marked fresh distinct odd bases p_i=q+t_i with 0=t₁<⋯<t_k=T and fixed positive heights e_i. Put B=∑e_i, let H be the remaining deficient cofactor with d=2H−σ(H)>0, and suppose the marked product L(q) gives positive excess E. Write

    L(x)=∏(x+t_i)^{e_i},  F(x)=∏σ((x+t_i)^{e_i}),  G=F−L.

Then G(q)σ(H)=dL(q)+E. With n_j=#{i:e_i≥j} and η_i=1_{e_i≥2}, expansion at infinity gives

    G/L=k/x+c₂/x²+c₃/x³+⋯,
    c₂=n₂−∑t_i+binom(k,2),
    D=kc₃−c₂²=∑_{i<j}[(t_i−η_i)−(t_j−η_j)]²
                    −k(n₂−n₃)−k²(k²−1)/12.

For k≥4, ordered gaps satisfy |(t_j−η_j)−(t_i−η_i)|≥2(j−i)−1. Their squared sum minus the worst k(n₂−n₃) and constant term is at least k(k+1)(3k²−11k+2)/12>0. For k=3, the squared sum is at least 14 unless all η_i agree, and is at least 24 when they do; these bounds give D>0 after the same corrections. The extreme pair and finitely many bounded-gap patterns yield D≫_k(1+T)².

Set J=k²L−(kx−c₂)G. Its degree is B−2, leading coefficient −D, and its coefficient of x^(B−j) is O_{k,e}((T+1)^j). Thus q≫_{k,e}1+T implies |J(q)|≍_{k,e}(1+T)²q^(B−2). The exact equation gives G(q)|dJ(q)+k²E. If E is smaller than a sufficiently small fixed multiple of d(1+T)²q^(B−2), the dividend is nonzero and its size forces q≪d(1+T)²; otherwise the excess itself gives the complementary bound. Altogether

    q≪_{k,e} max{d(1+T)², [E/(d(1+T)²)]^(1/(B−2))}.

The constants depend on the fixed marked heights but not on the rank of H.

For k=2,B≥3, the same magnitude proof works except when the smaller base is a singleton, the gap is 2, and the larger height is a≥3. There G=2(x+2)^a−1 and J=2x, so G(q)|2dq+4E instead. For k=2,B=2, J=1−t² and the only zero-dividend resonance is E=d(t²−1)/4; otherwise divisibility gives q≪d(t+1)²+E.

## Fixed-excess and signed consequences

For fixed E>0 and a generic k≥3 cluster, the excess cannot cancel dJ once q is large relative to T. The divisibility gives d≫q/(1+T)², and σ(H)=(dL+E)/G≫dq. Since H>σ(H)/2,

    N=HL≫q^(B+2)/(1+T)².

If q=O(1+T), this same scale follows directly from N≥L≥q^B. In the exceptional singleton-gap-two pair, G≈q^a and its positive dividend give d≫q^(a−1) and N≫q^(2a+1), for fixed E and large q. If instead signed E<0 and k≥3, the leading sign makes dJ and E reinforce one another, giving q≪max(d(1+T)²,|E|^(1/(B−1))). These are cofactor-independent necessary size constraints, not restrictions on unmarked support rank or a nonexistence theorem.
