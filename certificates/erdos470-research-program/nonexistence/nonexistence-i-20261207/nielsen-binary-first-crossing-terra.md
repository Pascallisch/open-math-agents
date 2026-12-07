# Nielsen's product lemma at the marked first crossing

Nonexistence I, 7 December 2026. The arbitrary-height first-crossing approach, binary splitting and frozen odd-part extension are the director's. This note checks Nielsen's primary statement and the divisor bookkeeping, and records the failure of two naive integer substitutions. It uses the notation of `all-rank-height-first-crossing-terra.md` and concerns an odd strictly primitive abundant N=p^a M at its actual positive excess, with k=ω(M)≥1.

## The cited lemma and its actual hypotheses

Pace P. Nielsen, *An upper bound for odd perfect numbers* (2003), §2 Lemma 1, states: if integers 1<x_1<⋯<x_j and positive integers A,B satisfy

    ∏_{i≤j}(1−1/x_i) ≤ A/B < ∏_{i<j}(1−1/x_i),

then A∏x_i < (A+1)^(2^j). Nielsen describes his proof as a summary of R. J. Cook's earlier work; it invokes Cook's Lemma 2. The stated hypothesis requires distinct strictly increasing integers, not arbitrary rational or repeated denominators. Nielsen's Theorem 1 is a separate exact rational-abundancy size theorem. The argument has classical Egyptian-fraction/product ancestry associated with Kellogg and Curtiss, but their primary statements have not been checked here and no claim that either states this exact lemma is made. Source: https://mathdept.byu.edu/~pace/upper_bound_web.pdf, pp. 2–3.

## Squarefree and binary heights

If M is squarefree, order r_1<⋯<r_k and let j be the first index where saturated p and R_j=∏_{i≤j}r_i exceed index two. Such j exists by abundance, and equality is impossible modulo p. Set x_i=r_i+1, A=p, B=2(p−1). The x_i are strictly increasing integers and the lemma's first-crossing inequalities hold strictly. Since p^(a−1)R_j is a deficient proper divisor of N, the first-crossing identity gives p^(a−1)<σ(R_j)=∏x_i. Therefore

    p^a < (p+1)^(2^j) ≤ (p+1)^(2^k),
    a < 2^k log_p(p+1) ≤ (log_3 4)·2^k.                         (1)

This removes the log k from a/τ(M), with τ(M)=2^k. The argument does not use a numerical value for the true E.

More generally if every b_i+1 is a power of 2, the factorization

    σ(r^(2^v−1))=∏_{h=0}^{v−1}(r^(2^h)+1)

provides integer denominators x=r^(2^h)+1. They are all distinct, including across different prime bases, by unique factorization of their x−1. Sort these x. Selecting an initial portion takes the lower h levels for each base and therefore corresponds to an actual divisor of M. The same first-crossing lemma gives

    p^a < (p+1)^τ(M),   a/τ(M) < log_3 4.                       (2)

## Arbitrary heights with a frozen odd part

Write each b_i+1=2^{v_i}u_i with u_i odd and define R_0=∏r_i^{u_i−1}. Then

    σ(r_i^{b_i})=σ(r_i^{u_i−1})∏_{h=0}^{v_i−1}(r_i^{u_i2^h}+1).

All binary denominators x=r_i^{u_i2^h}+1 are distinct across bases and levels. In sorted order their initial sets represent genuine divisors R with R_0|R|M. If saturated p already crosses with R_0, the deficiency of p^(a−1)R_0 gives p^a<pσ(R_0), so the final claim is immediate. Equality at any stage is impossible since p∤R. Otherwise apply Nielsen to the first strict crossing with A=pσ(R_0), B=2(p−1)R_0. The actual proper-divisor deficiency gives p^a<A∏selected x, and the number selected j is at most ∑v_i. Hence

    p^a < (pσ(R_0)+1)^(2^j)
        ≤ (pσ(R_0)+1)^[τ(M)/τ(R_0)].                           (3)

The conclusion is valid for all heights without a repeated-denominator extension of Nielsen. It does not by itself remove log k uniformly: when every b_i is even, all v_i=0 and R_0=M, so (3) reduces to the much weaker p^a<pσ(M), with the full odd-part sizes still uncontrolled.

The exact telescoping identity

    r^b/σ(r^b)=∏_{h=1}^b (1−1/σ(r^h))

does produce integer unit-product factors for every height, but different prime-power blocks are not known here to have distinct σ(r^h). It is not legitimate to invoke Nielsen's strictly increasing lemma on an unverified multiset. No claim that collisions necessarily occur in the present prime-power class is needed for this scope warning.

## Naive integer replacement fails at an actual primitive input

N=1575=7·3²·5² has true E=74 and is strictly primitive abundant: the deficiencies of the three maximal deletions are 47,58,6 in base order 7,3,5. Mark p=7. The exact per-block denominators for M=3²5² are 13/4 and 31/6, and their reciprocal product is 225/403<7/12. Replacing them by r+1 gives 4,6 and product 5/8>7/12, so the first-crossing hypothesis fails. Replacing them by r gives 3,5 and product 8/15<7/12, but bounds the product 15 rather than the required σ(M)=403. Thus neither shortcut transfers Nielsen to arbitrary heights.

## Large marked base

The director's proposed bound also checks: if p≥4k(k+1), then a≤τ(M)−1 for arbitrary heights. Before the first saturated-p crossing, the general inequality gives r_1−1<k(1+p/(p−2))<2k+1, so r_1≤2k+1. For subsequent terms it gives r_i+1<2kpU_(i−1), hence Y_i=2kpU_i satisfies Y_i<Y_(i−1)^(b_i+1). At the first block,

    Y_1<2kp(2k+2)^{b_1}≤p^{b_1+1},

because p≥2k(2k+2). At the crossing Y_j<p^{τ(R_j)}≤p^{τ(M)}. From p^(a−1)<U_j=Y_j/(2kp), one obtains p^a<p^{τ(M)}/(2k), as claimed. This large-p result is uniform in the heights; the arbitrary-height small-p regime remains unresolved.
