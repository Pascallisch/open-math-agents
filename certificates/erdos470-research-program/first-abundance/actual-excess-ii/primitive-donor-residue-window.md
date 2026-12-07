# Donor-supported pure-row repair without an assumed complete core

Terra, 2026-12-07. This is a physical same-E sufficient condition derived from the residue fiber in `pure-row-residue-and-inheritance.md`; the known N=342225 control and its earlier witness were already recorded in `two-deletion-central-obstruction.md`. The theorem is rank-free and applies in particular to strictly primitive inputs, but it does not assert that its donor support or excess window is forced for every least odd weird candidate.

Let N=M p^a q^b be odd abundant, p≠q prime, gcd(M,pq)=1, and E=σ(N)−2N>0. Let A=U(Mp^(a−1)) and T=Mq^(b−1). Suppose A contains an actual interval [g,h]. Choose p−1 distinct divisors d₁,…,d_(p−1) of T, and a subset B₀⊂Div(T) disjoint from them. Put S=Σd_i and b₀=Σ_(d∈B₀)d. If

    pg+q(b₀+S) ≤ E ≤ ph+qb₀,                                  (1)

then N is semiperfect.

Indeed each d_i is nonzero modulo p. Starting from {0}, adjoining a nonzero residue to a proper subset of Z/p strictly enlarges its subset-sum set, since a nonzero translation generates the group. After p−1 donor coins their subset sums cover every residue. Choose a donor subset of sum v with q(b₀+v)≡E mod p. The disjointness of B₀ and the donor coins makes b₀+v a physical T digit. Bounds (1) place x=(E−q(b₀+v))/p in [g,h], hence x is a physical A digit. The p-row subset px and q-row subset q(b₀+v) are disjoint, proper N-divisors summing to the same actual E. No arbitrary matching digit or normalized completeness is assumed.

## A concrete support condition

Suppose further that p=3, a≥4, b≥2, 25|M and q≥7. The whole factor 675=3³·5² divides Mp^(a−1), so U(Mp^(a−1)) contains [23,542]. This interval follows from the eight physical divisors

    1,3,5,9,15,25,27,45,

whose subset sums contain [23,107]; then adjoining the distinct divisors 75,135,225 extends successively to [23,182], [23,317], [23,542]. The small eight-coin claim is exactly checked in the accompanying script.

In T=Mq^(b−1), reserve the distinct divisors 25 and 5q, and use 1 and 5 as the two free donors. Because q≠5, all four coins are distinct. Thus b₀=25+5q, S=6 and the four optional subset sums {0,1,5,6} cover all residues mod3. Condition (1) becomes the explicit actual-excess window

    69+q(31+5q) ≤ E ≤ 1626+q(25+5q).                          (2)

Every actual N satisfying these hypotheses and (2) is semiperfect; no interval hypothesis remains beyond the stated divisor support. This is a sufficient structural theorem at unrestricted rank, not a claim of an infinite primitive family or that an actual miss must have the support.

For the strictly primitive input N=342225=25·3⁴·13², E=1983 and (2) reads 1317≤1983≤2796. The matching optional donor subset is empty: b₀=90, x=(1983−13·90)/3=271=1+45+225. The resulting distinct proper divisors are 3,135,675,325,845. This is the same actual E as in the earlier five-coin witness.

For q=13, the input already contains the abundant divisor 342225; strict primitivity therefore forces equality N=342225. The theorem does not use this fact for other q and does not purport to prove those cases are realizable. In particular the nonprimitive inheritance controls do not refute the conditional statement.

`primitive-donor-residue-check.py` verifies the finite seed, the donor residues, the actual excess and strict prime deletions for the regression, and its five literal divisor coins. The modular donor argument and arbitrary-rank extension are the proof, not a census.
