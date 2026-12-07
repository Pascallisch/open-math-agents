# Common gcd and several physical block deletions

Nonexistence I independent audit, 7 December 2026. The ordered-pair allocation lemma was supplied by the director. This note checks it for arbitrary odd N and records its exact denominator consequence. No least-weird or abundance hypothesis is needed until explicitly stated.

Write N=∏_{i∈I}r_i^{a_i}, H=gcd(N,σN). A deletion S removes a set of full blocks, leaving M_S. Suppose a family of k deletions has the property that every ordered pair (i,j) of distinct input blocks survives in at least t retained cofactors. Then

    H^t | ∏_S gcd(M_S,σ(M_S)).                                  (1)

For proof, fix r_i and put u=min(a_i,v_{r_i}(σN)). Since σ(r_i^{a_i})≡1 mod r_i, distribute u units of r_i-valuation among donor outputs σ(r_j^{a_j}), j≠i, respecting each output's capacity. For each retained cofactor containing both i and j, the units allocated to (i,j) occur in its σ-output. At any cofactor the sum of its allocated units is ≤u≤a_i, so they also fit its gcd with the recipient block. Each allocated unit survives at least t times, yielding the r_i valuation of (1). Other possible common primes are already among the r_i. This argument does not assume distinct donors or squarefree N.

Three deletions of pairwise disjoint full-block pairs have t≥1: each ordered pair of blocks can be hit by at most two of the three deleted pairs. For general disjoint deletion sets of any sizes, k such deletions give t≥k−2. The family is counted with multiplicity if it is a multiset.

For each S define the reduced denominator D_S=M_S/gcd(M_S,σ(M_S)) of σ(M_S)/M_S. Then (1) yields the integer divisibility

    ∏ D_S | (∏ M_S)/H^t.                                        (2)

For three disjoint deleted pair-products T_1,T_2,T_3 and P=T_1T_2T_3|N, this becomes

    ∏ D_i | N^3/(H P).                                           (3)

This can be used as a simultaneous exact denominator budget: any independently established divisibility of the three D_i must fit the integer on the right, not merely three unrelated size bounds. For odd N, H=gcd(N,E) with E=σN−2N, including physical actual E. For the denominator B_S=2M_S/gcd(2M_S,σ(M_S)) used in the C-linear pair theorem, B_S=D_S if M_S is nonsquare, and B_S=2D_S if M_S is square. Thus if s of k retained cofactors are nonsquare, ∏B_S divides 2^(k−s)(∏M_S)/H^t; all are nonsquare if N has at least three odd-height blocks and the deletions each remove two blocks. Formula (3) then applies directly to the product of the B_i. These bounds do not assume gcd(N,E)=1 or compare cofactors from different integers.

## Sharp physical control

Take N=3·13²·7·19·31·37=77343357 and delete the pairs (3,7), (13,19), (31,37). The corresponding full-block products are 21, 3211, 1147. Direct arithmetic gives H=57 and

    gcd(M_i,σ(M_i)) = 19, 1, 3,
    D_i = 193843, 24087, 22477.

Thus the product of the three cofactor gcds is exactly H, and equality holds in (3); all retained cofactors are nonsquares, so the B-product has the same equality. At 3, the sole donor is σ(13²)=183, and only the third deletion retains both 3 and its donor. This example is deficient, so demonstrates sharpness of the arbitrary-odd arithmetic lemma, not that of the least-weird subclass.

## Scope of the C-linear comparison

If the C-linear crossing theorem applies to the same physical N and all k deleted pairs satisfy its large-shift branch, then its bound T_i<16^6(2M_i/g_i)^4 E/g_i and (1) give

    E > H^(5t/k) (∏T_i)^(5/k) / (16·16^6 N^4),

using g_i=gcd(σ(M_i),2M_i)≥gcd(M_i,σ(M_i)). This needs the large branch for every deletion; the exact denominator budget (2) does not. For three disjoint pairs t=1, P≤N and H≤N, so the displayed lower-bound expression is at most 1/(16·16^6 N^(2/3)), less than 1. Therefore this particular multiplicative excess estimate adds no restriction to E being a positive integer. It would be incorrect to interpret it as an unconditional new lower bound of useful size. A nontrivial application must use extra arithmetic restrictions on the individual reduced denominators, or a different combination of the crossing equations.
