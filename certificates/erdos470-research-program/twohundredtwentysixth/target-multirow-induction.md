# Target-specific multirow induction without clustering

Let N be strictly primitive abundant and odd, E=σ(N)−2N. Choose H>1 and V with N=HV, gcd(H,V)=1, and let distinct w₁,…,w_k be divisors of V, all greater than 1, with k≥2. Suppose proper-divisor sums of H contain every integer in [g,h]. Pick any explicitly represented sum F of proper divisors of N which uses no divisor in any of the selected rows

    {d : d|H, d<H} and {wᵢd : d|H, d<H},  1≤i≤k.

Then define finite integer sets by

    R₀={E−F},
    Rⱼ = (⋃_{x=g}^h (Rⱼ₋₁−wⱼx)) ∩ [g(1+Σ_{i>j}wᵢ), h(1+Σ_{i>j}wᵢ)],   1≤j≤k.  (1)

If R_k is nonempty, E is a proper-divisor sum of N and hence A_p∩B_p is nonempty for every p|N. In fact R_k≠∅ is **equivalent** to a representation of E−F using one coefficient in [g,h] in each of these k+1 rows. The equivalence is relative to this particular seed; it is not a necessary condition for semiperfection in general.

Proof. The rows are pairwise disjoint by gcd(H,V)=1, and all their coins are proper in N because d<H. By induction, Rⱼ consists exactly of the remaining targets after choosing coefficients in the first j scaled rows, subject to the necessary range for the still-unselected rows. The interval clipping discards no feasible completion. At j=k, the clipping interval is precisely [g,h], which is represented by the unscaled row. Every choice of coefficients can be realized independently, as can F. Split the resulting proper-divisor sum into p-divisible and p-free terms to obtain t∈A_p∩B_p. No restriction is imposed on ratios or separations among the selected row multipliers.

For three rows (k=2) this gives a compact, exact test for the chosen seed. Set u=w₁, v=w₂, assume u<v and write d=v−u>0, G=E−F. There is a seed representation if and only if some integer m∈[2g,2h] satisfies

    max(g,m−h, ceil((G−um−h)/d))
       ≤ min(h,m−g, floor((G−um−g)/d)).                  (2)

Indeed m=x+y and G=um+dy+z for x,y,z∈[g,h]; the displayed bounds are exactly the allowable y values. In contrast with a translated-interval fold, (2) does not require d≤h−g+1: it directly tests whether the actual target hits one of the separated residue blocks. For k>2, (1) gives the corresponding exact induction. Empty R_k rules out only this chosen seed, not all possible overlap certificates.

## Actual odd first-crossing control

Take N=15015=105·11·13 and E=2226. Every prime-direction predecessor is deficient; their deficiencies for p=3,5,7,11,13 are respectively 1946,630,258,42,6. There is no pair of distinct proper divisors of N summing to E (replay below), so the two-divisor test cannot prove this case.

For H=105, proper-divisor sums contain [18,69]. Take F=11H=1155, u=11, v=13, m=80, x=19, y=61 and z=69. Then x+y=m and

    2226 = 1155 + 11·19 + 13·61 + 69,
    19=1+3+15,   61=5+21+35,   69=1+5+7+21+35.

All three coefficient representations use proper divisors of 105; the three rows and F are disjoint. For p=13 the explicit overlap is t=61 and E−13t=1433∈S(1155). Here L=172, so t lies in the required truncation.

Reproducible literal finite verification:

    python3 first-abundance/target-multirow-control.py

## Remaining gap

The induction is an exact certificate for a chosen collection of rows, center and extra sum F. It does not prove that some choice succeeds for every strictly primitive abundant odd N; when (2) or (1) fails, that merely excludes the corresponding seed. The control shows genuine higher-additive complexity but is not a weird candidate.
