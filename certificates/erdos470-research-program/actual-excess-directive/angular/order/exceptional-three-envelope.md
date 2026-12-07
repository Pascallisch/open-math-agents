# Every prime-power block of a smallest odd weird number is bounded by the complementary divisor count

Director's synthesis, 7 December 2026. Let σ(n) be the sum of positive divisors, τ(n) their number, and I(n)=σ(n)/n. Suppose N is odd, σ(N)>2N and every proper divisor is deficient (σ(d)<2d). For **each** prime p let p^a be its exact power in N and write M=N/p^a. Then

    a+1 ≤ τ(M), equivalently (a+1)² ≤ τ(N).

The constant is sharp. The strictly primitive abundant 945=3³·5·7 has 3+1=τ(35). A least odd weird number meets the hypotheses: semiperfectness passes to multiples and a smaller abundant nonsemiperfect divisor would itself be odd weird. The statement holds at any size, rank, actual excess and collection of exponents. It leaves, among other possibilities, every squarefree profile with at least two primes compatible with this condition. It supplies no semiperfection certificate by itself.

## The input and the reset

The [mixed product comparison](convex-prime-block-crossing.md) gives the answer for p≥5. It applies to any positive integers α<β. For tail blocks r_i^c_i, let S_i=σ(r_i^c_i). Order the blocks by the increasing actual slope of log(S_i/r_i^c_i) as a function of log S_i, varying the base at fixed exponent. At the first crossing of β/α by the tail index, α∏S_i<(α+1)^d, where d=∏(c_i+1) through the crossing. Its proof by convexity, summation by parts and induction is in the linked manuscript.

Write N=3^aM, 3∤M. Suppose a≥τ(M). For a full-block divisor F of M, put α/β=3σ(F)/(4F) in lowest terms and z=3^τ(F). If R is a product of further full blocks and α σ(R)>βR, deficiency of the divisor 3^(a−1)FR gives

    3^a < α σ(R)/(α σ(R)−βR).

The denominator is a positive integer. Equality α σ(R)=βR is impossible modulo 3 in the original ratio. The full M crosses the saturated 4/3 threshold by abundance. If α<β, order the remaining blocks as in the comparison. At no prefix through the first crossing can α∏S_i<z^{d_i}, where d_i=∏(c_i+1) at that prefix. Indeed, at crossing the displayed deficiency bound gives a contradiction immediately. At an earlier prefix, the integer numerator plus one is at most z^{d_i}. The cited comparison on the suffix up to the crossing then bounds its final numerator strictly below z^{d_final}≤3^τ(M). In particular a reduced α<z already excludes any completion of F, whether F itself crosses or crosses later. This reset applies to any chosen full blocks before sorting the remaining blocks.

## Uniform control of large remaining primes

Suppose α<β and every remaining prime is at least L. Choose h≥1. The following three exact inequalities suffice to exclude the prefix at arbitrary remaining rank and exponents:

    α(L+1)^h ≤ z^{2^h},       L+1 ≤ z^{2^{h−1}},
    [L/(L−1)]^h · (Z−1)/(Z−3) < β/α,       Z=z^{2^h}.

If the crossing uses at most h blocks, their index is below [L/(L−1)]^h. Otherwise compare the first h blocks to virtual blocks at base L and the same heights. Each actual cost S_i individually dominates its virtual counterpart. At h the product of virtual costs multiplied by α is at most z^{d_h}. For all heights one this follows from the first inequality. Increasing one height by one multiplies the upper estimate (L+1)^{Σc_i} by L+1, and the right side grows by at least z^{2^{h−1}}. For each later block use virtual base z^{d_prev}−1. Its divisor sum is at most z^{d_i−d_prev}. Every prefix log-cost of the actual blocks therefore dominates its reference value, by the impossibility of a cheap prefix just proved. Convex tangents at actual slopes and Abel summation give actual total log-index at most its reference value. The virtual suffix has total reciprocal cost at most Σ_{j≥0}1/(Z^{2^j}−2)<2/(Z−1), using 2^j≥j+1 and Z^{2^j}≥4. Its index product is bounded by 1/(1−Σ), giving the last displayed factor. This contradicts the true crossing.

When h=1 the same three inequalities suffice even if some remaining prime s<L. Take its full power s^e into the core. Its numerator before reduction is at most αL^e<z^{e+1} because α(L+1)≤z² and L+1≤z. The reset closes every completion. This two-case comparison will finish the proof.

## Exhaustive reduction at the first small prime

If 5 and 7 both divide M, use the physical divisor J=35 to get 3^a<3σ(J)/(3σ(J)−4J)=36, so a≤3<τ(M). If neither divides M the large-prime comparison with α=3, β=4, z=3, L=11, h=3 applies. The crossing exists, so M cannot consist of no further primes here.

It remains that M contains exactly one of q=5,7. Freeze q^b and write its reduced ratio as above, z=3^{b+1}. For q=5 and b≥4, use h=1, L=19, β/α>16/15. For q=7 and b≥7 use h=1, L=11, β/α>8/7. The cost checks α(L+1)≤z² at the displayed starting height follow already from α<3q^{b+1}/(q−1). The left bound grows by q per height, the right side by 9. All other required inequalities improve with b. This leaves three and six possible small heights respectively.

For each of these nine roots, an α<z root closes directly. Otherwise apply the large-prime comparison for the (L,h) of the exact replay table. It forces a next prime 11≤r<L. On freezing r^c, reduce the fraction. If its numerator is below z^{c+1}, the reset closes it. Two monotone cutoffs certify all large c: if r<z and αr^{c+1}<(r−1)z^{c+1}, this persists at larger c and bounds αS_c; if αS_c>βr^c and αS_c/(αS_c−βr^c)<z^{c+1}, this persists because the ratio on the left decreases. All possible finite rows below these cutoffs and the four expressly unresolved arbitrary-height rows are enumerated with integer arithmetic in [the replay](exceptional-three-prefix.py) and its [output](exceptional-three-prefix.out). There is no cutoff on N or on the rank.

The finite rows are (q,b)=(5,2) with (r,c)=(17,1),(17,2),(19,2),(23,2),(23,4),(23,6), and (q,b,r,c)=(7,2,13,2). The four remaining rows are q=5,b=1 and r=11,13,17,19 at arbitrary c.

For these four rows there must be a third prime, since even r at saturation leaves the frozen index under threshold. For r=11 its remaining threshold exceeds 100/99. Three virtual bases L=401 force a third prime s<401. For r≥13 the corresponding threshold exceeds 40/39, and L=127 suffices. Uniformity in c follows from α≤9(r+1)^c and z=9^{c+1}: the cost comparison holds at c=1 and improves by at least 9^8/(r+1). The replay checks the other two large-prime comparisons at c=1, their worst point. If c≥2 and s^e is the full new block, its unreduced numerator is at most 9S_c(r)L^e. At c=2,e=1 the worst values in the two groups are 9·133·401=479997 and 9·381·127=435483, both smaller than 9^6=531441. Increasing c raises S_c by at most r+1<81. Increasing e multiplies the estimate by L<9³. Thus the strict reset holds for all c≥2 and all e≥1. At c=1 the four reduced numerators are 54,63,81,18 and only r=17 survives the test at z=81.

## The eight terminal certificates

All the remaining ratios are below the saturated threshold. Listed in the order (q,b,r,c), the single virtual bases L are

    (5,1,17,1) 22       (5,2,17,1) 66       (5,2,17,2) 83
    (5,2,19,2) 55       (5,2,23,2) 36       (5,2,23,4) 37
    (5,2,23,6) 37       (7,2,13,2) 19.

The replay checks all three h=1 inequalities for each reduced numerator and denominator by exact cross multiplication. The two-case comparison above then excludes the entire tail in every case, with arbitrary additional prime factors and heights. This contradicts a≥τ(M) and completes the proof.

## Credit and verification

The director developed the convex comparison and its prime-exponent application, the variable-height reference argument, the finite prefix reduction and its terminal certificates. Terra Nonexistence I independently reconstructed the mixed-envelope method and all eight terminal certificates. Terra Nonexistence II independently audited the root arithmetic, reset conditions, under-threshold cases and exceptional small-prime branches, and contributed the signed-deficit improvements and the physical control 945. The unit-factor product comparison has a Nielsen/Cook antecedent documented in the companion paper. Independent external review and literature priority are separate outstanding questions. The full proof has not been formalized in Lean.
