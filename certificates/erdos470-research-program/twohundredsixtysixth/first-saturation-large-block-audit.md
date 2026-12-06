# Audit: first saturated crossing and large complete blocks

Let N be odd abundant with excess E>0. Select k distinct complete blocks Q_i=p_i^{a_i} and write N=A∏Q_i, (A,∏p_i)=1, with p₁<⋯<p_k. If A is perfect, N is semiperfect: all divisors of A scaled by proper divisors of N/A sum to E. If A is abundant, E≥(σ(A)−2A)∏Q_i≥min Q_i. It remains to consider A deficient.

Put J_j=I(A)∏_{i≤j}p_i/(p_i−1) and D_j=A∏_{i≤j}(p_i−1). Each J_j differs from 2: for j>0, the largest saturated prime p_j divides its numerator but no factor of D_j; j=0 is deficient. Let j be the first index with J_j>2. It exists because J_k>I(N)>2. For i≤j, the positive difference 2−J_{i−1} has denominator D_{i−1}, hence is at least 1/D_{i−1}. Also

    2 < I(N) ≤ J_{i−1}(1+1/(p_i−1))^k.

Taking C_k=2(2^k−1) gives p_i−1≤C_k D_{i−1} and, inductively,

    p_i−1 ≤ (C_k A)^(2^(i−1)).

At the crossing, J_j≤3 and saturation versus actual powers gives

    J_j−2 ≤ E/N + J_j∑_{i≤j}1/(p_i Q_i).

Let M=min_i Q_i. Multiplying by D_j and using N=A∏Q_i, the E/N term loses the factor A and is at most E(C_k A)^(2^j−1)/M^k. In the i-th correction term, (p_i−1)/p_i<1 cancels that prime denominator; the remaining factor is at most (C_k A)^(2^j−1)/M. Since the positive rational J_j−2 has numerator at least 1 over D_j,

    1 ≤ (C_k A)^(2^j−1)[E/M^k+3k/M].

Thus M≪_{k,E}A^(2^k−1), independently of the rank or factorization of A. Apply this to the k largest complete prime-power blocks. If Q_k is the kth largest, then A≤N/Q_k^k, and every weird N satisfies

    Q_k ≪_{k,E} N^((2^k−1)/(1+k(2^k−1))).

For k=2 the exponent is 3/7. This is an upper bound at fixed k,E, not an unrestricted rank bound or an odd-weird exclusion. The cancellation and cofactor-independent formulation are the audited point; no priority claim about related earlier first-saturation arguments is made.
