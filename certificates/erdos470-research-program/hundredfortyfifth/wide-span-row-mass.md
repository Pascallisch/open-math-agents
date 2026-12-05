# A degree-mass criterion for wide prime spans

Let C>1 be odd with S=σ(C), proper-divisor sum s, proper subset-sum spacing Δ, and center [F,s−F]. Let its divisors be 1=d₁<d₂<⋯<d_t=C, and let ρ=max_{2≤i<t} d_{i+1}/d_i (take ρ=1 if the index set is empty). Let B=∏_{i=1}^m q_i^{a_i}, with m≥2 distinct fresh primes q1<⋯<qm, adjacent ratios q_{i+1}/q_i≤2, and all a_i≥1. Put T=Σa_i. For each degree j define u_j and V_j as the least and greatest degree-j divisors of B, and M_j as their sum. Assume an initial construction from proper-C coins and bare q_i has supplied the symmetric band [F+L,s−F+Σq_i−L] of width at least max(C,d₂q1). Assume also

    M_j≥ρ u_j                               (1≤j<T),
    (S−1)M_{j−1}≥u_j                        (2≤j<T),
    (S−1)M_{T−1}≥ΔB.

Then all proper-divisor coins of CB fold into one interval [F+L,σ(CB)−CB−F−L]. In particular, if CB is abundant with excess E≥F+L and CB≥F+L, it is semiperfect. The full cofactor scale B is excluded from all full-C rows; at B only proper-C divisor coins are used. The initial band must have the stated symmetric endpoints, not merely a sufficient width.

Proof. Add the old full coin C. The degree-1 bare coins are already involved in the band, so do not add them again. Add d₂q_i in increasing order; width admits its first coin, and adjacent ratios ≤2 let every next coin join. Its contribution is d₂M1. For each further old divisor d_{i+1}, the completed preceding row contributed d_i M1≥d_{i+1}u1. Thus the first coin of the new row joins; the remaining sorted coins join using successive ratio ≤2. Once degree 1 is complete the nonbare rows alone contributed (S−1)M1.

At any subsequent degree j<T, degree-j scales sorted increasingly have ratio ≤2: bounded exponent vectors of fixed degree are connected by adjacent-coordinate unit transfers, whose scale ratios are ratios of adjacent base primes. If a sorted gap exceeded 2, that graph would be disconnected. By (S−1)M_{j−1}≥u_j the first bare coin joins, and then all other bare scales join in order. Next append each old-divisor row in order as above, using M_j≥ρu_j. Once complete, degree j contributes at least (S−1)M_j, ready for the next degree. The preceding degree similarly provides ΔB width at the top, where the subset sums of the proper-C row have gaps at most Δ. Reflection after all proper coins are included yields the stated endpoint.

Condition M_j≥ρu_j is automatic when m≥ρ. For 1≤j<T choose the maximum degree-j monomial V_j. Its positive-coordinate set A and nonfull-coordinate set T_j cover all m base indices; at least |A||T_j|−|A∩T_j|≥m−1 distinct one-unit swaps produce other degree-j monomials. There are therefore at least m degree-j monomials, all ≥u_j. Here A∩T_j has at most one index for V_j: it is the possible partially filled boundary in the greedy maximizer.

The same maximal-monomial swaps yield a stronger lower bound where useful:

    M_j/V_j ≥ 1 + (Σ_{i∈A} 1/q_i)(Σ_{i∈T_j} q_i) − |A∩T_j|.

Unlike a uniform minimum/maximum-prime ratio, this uses the actual occupied high-base/unsaturated low-base cut. It can be substituted into either cross-degree inequality, while exact M_j may be computed as a coefficient of ∏_i(1+q_i x+⋯+q_i^{a_i}x^{a_i}).

Limitation/control: 101,199,397,787,1571,3137 are prime and have successive ratios <2, yet at degree T−1 with each exponent 1, M_{T−1}/V_{T−1}=Σ101/q_i=608774058670320/306414292814947<2. Thus adjacent ratio alone does not force the former sufficient condition M_j/V_j≥P⁺(585)=13; it does not exhibit a missing subset sum. The new ρ criterion is substantially weaker and cross-degree/top inequalities still require verification. No exact-excess or unrestricted-span conclusion follows without these explicit conditions.
