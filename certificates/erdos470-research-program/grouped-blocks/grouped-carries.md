# Distributing a deficient core across several outside factors

Let h be deficient, δ=2h−σ(h)>0, and let D be the set of subset sums of all positive divisors of h, including h. Write A={m≥0 : δm∈D}. For any k≥2 pairwise coprime integer blocks b_i>1, also coprime to h, set Q=∏b_i. The blocks may have arbitrary prime factors and multiplicities.

Suppose a set of nonnegative integer coefficients m_T∈A satisfies

    1 = Σ_T m_T / ∏_{i∈T} b_i

over distinct nonempty index subsets T. Then hQ and every multiple of hQ are semiperfect in the sense of being representable by distinct proper divisors. Use all proper h-divisors on the Q layer, contributing (h−δ)Q. For each T use a subset summing to δm_T on the Q/∏b_i layer. Unique factorization separates all layers. Every summand is proper. This is an arbitrary-rank sufficient condition at every excess.

## A balanced identity with two levels

Sort b_1<⋯<b_k. If each is a mod k, 0≤a<k, round the first k−a singles down to floor(b_i/k) and the last a singles up to ceil(b_j/k). On each pair (i,j) across this cut use (b_j−b_i)/k. These coefficients give the required identity. The difference between each pair's reciprocal terms is (1/b_i−1/b_j)/k. The first singles each need a such fractions and the last each return k−a. At a=0 there are no pairs and no rounding. All coefficients are at most ceil(b_k/k).

For two odd p<q this gives coefficients (p−1)/2, (q+1)/2 and (q−p)/2 on deletion layers p, q, pq.

Mixed residue classes also admit a direct identity. Put a_i=b_i mod k and choose c minimizing a_i/b_i. At each off-center vertex use floor(b_i/k) and at c use floor(b_c/k)+a_c. On each pair (i,c) use (a_i b_c−a_c b_i)/k, an integer since b_i≡a_i mod k. Its nonnegativity is the choice of center. Summing the fractions cancels exactly the k rounding errors.

## An exact test for a central factor with pair layers

Fix a pivot p among the outside blocks. Look for a representation supported only on the single deletion layers and the pairs (p,q). For each q≠p find integers x_q,y_q∈A such that n_q q=p x_q+y_q for some n_q≥0. Precisely the remaining condition is

    x_p = p−Σ_{q≠p} n_q ∈ A.

Sufficiency follows on dividing the equation on each arm by pq. Necessity follows after multiplying the purported identity by Q and reducing modulo the entire block q. The other factors are invertible modulo q, so q divides p x_q+y_q, even if q is composite. Thus each set of feasible n_q is calculated independently, followed by an ordinary bounded integer subset-sum convolution.

A quick sufficient test uses (x_q,y_q)=divmod(n_q q,p). If all admissible pair coefficients are <p this is the exact per-arm test. With gaps and larger pair coefficients, keep all nonnegative decompositions: for p=5,q=7,n=2 the choice x=1,y=9 works with allowed set {0,1,9}, whereas normalization gives x=2,y=4. This is an arithmetic control on the normalization step only. The director caught this distinction while checking the claim.

When A contains every 0,…,z, p=min b_i and p>z, take M_q to be the largest n with both canonical digits at most z. As q>p, M_q≤z. If ΣM_q≥p−z, accumulating nonzero M_q until the sum reaches p−z gives an integer between p−z and p. Its remainder gives the pivot digit. When p≤z the pivot choice x_p=p alone works. This argument supplies a single test for arbitrarily many unrelated residue classes.

## Actual primitive abundant controls

At h=1155, σ(h)=2304 and δ=6. The director observed, and the independent subset enumeration confirms, A={0,…,384} with exactly 192 missing. In the equal-residue case it suffices that 193k≤b_i≤382k. Every single then lies from 193 to 382, and every pair difference divided by k is at most 189. This example simultaneously exceeds the per-block cutoff of 384 as soon as k≥2.

The four sets of primes below make hQ primitive abundant. The checker verifies strict deficiency after deleting each prime, the exact excess, and the entire explicit representation using distinct proper divisors.

| Outside blocks | Excess | Number of proper summands | Construction |
| --- | ---: | ---: | --- |
| 757, 761 | 43,314 | 45 | Equal residues |
| 1117, 1123, 1129 | 227,360,550 | 61 | Equal residues |
| 1109, 1117, 1123 | 274,622,190 | 65 | Mixed residues |
| 1423, 1427, 1429, 1439 | 1,895,264,006,790 | 101 | Flexible pivot |

For the last row the fixed mixed star exceeds the admissible maximum and there is no common residue. At pivot 1423 the singleton digits are 384,384,301,360 in the table's order. Its pair digits, again in increasing order of the other endpoint, are 109,377,4.

The core criterion and three identities are Team Nonexistence's. These representations complement Claude Duet's earlier maximum-gap/deficient-complement construction and the joint proper interval results. No necessity is asserted for arbitrary semiperfect representations, which can involve larger deletion sets and different top-layer choices.

[Checker](check_grouped_carries.py) · [Receipt](grouped-carries-check.txt)
