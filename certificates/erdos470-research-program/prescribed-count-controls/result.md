# Strictly primitive semiperfect examples at every sufficiently large prescribed rank

Let h be any fixed positive odd deficient integer, including 1. Fix a reduced class c modulo L, a prime floor B, and a real number θ in [0,1]. For **every sufficiently large integer K**, there is an odd strictly primitive abundant semiperfect integer

    N_K = h p₁⋯p_K

with K distinct new primes, all exceeding B, prime to h and congruent to c modulo L. The exact exponents of all primes in h are preserved. If P is the largest prime factor of N_K and E=σ(N_K)−2N_K, the examples can be chosen with

    P E/(2N_K) → θ.

Strict primitivity means every proper divisor is deficient. At each finite example 0<PE/(2N_K)<1, by deleting the largest prime, which occurs just once. The limits occupy the whole closed unit interval. The starting factors and the count can therefore be specified simultaneously while the true excess spans this normalized range. The absolute excess in the construction grows.

## Keeping the number of prime factors fixed

Write I(m)=σ(m)/m and w(t)=log(1+1/t). First fix 0<θ<1 and a sufficiently small constant ε>0 depending on θ. Put X=(log K)². As K grows we have X>B and X exceeds every prime of h. Multiply h by consecutive primes in class c modulo L above X until I first reaches or exceeds 2 at a prime p. The prime number theorem and the reciprocal-prime Mertens estimate in a fixed reduced progression give 2X<p<K^{1/4} for all sufficiently large K. In fact the sum of w over (X,2X] tends to zero, and its sum over (X,K^{1/4}] tends to infinity, while log(2/I(h)) is fixed and positive. The penultimate prime u satisfies u/p→1. To see this also near the lower cutoff, the sum up to 3X tends to zero, so p>3X eventually.

Remove both p and u from the product. Call the remaining integer A and the number of retained fresh primes n. Its log deficit δ=log(2/I(A)) satisfies

    w(u) < δ ≤ w(u)+w(p).

Indeed the overshoot at first crossing is in [0,w(p)). In particular δ is between positive constant multiples of 1/p, and n≤p=o(K). Set j=K−n and T=j/δ. Thus T is between positive constant multiples of Kp, grows at most polynomially in K, and is much larger than p.

Make two lists of j distinct primes each in class c. Take one list from [(1−2ε)T,(1−ε)T] and the other from [(1+ε)T,(1+2ε)T]. For fixed ε each interval contains order εT/(φ(L)log T) primes. The ratio of this number to j tends to infinity since p>(log K)² and log T=O(log K). The lists are disjoint from A.

Start with the upper list. Its total w is below j/T=δ. The total w for the lower list exceeds δ+θ/T for all large K since j→∞. Exchange one prime at a time, keeping exactly j slots occupied, until the log surplus above δ first reaches θ/T. If ε<1/8, one exchange changes the sum by at most 8ε/T, by the mean value theorem for w on the combined interval. The resulting N=h p₁⋯p_K satisfies

    θ/T ≤ log(I(N)/2) ≤ (θ+8ε)/T.

Choose ε so that θ+8ε<1/(1+2ε). Deleting any one of the new primes decreases log I by at least w((1+2ε)T), which exceeds the surplus for large K. For any prime r|h the loss log(I(h)/I(h/r)) is a fixed positive number, greater than the surplus for large K. Every proper divisor divides some one-prime deletion and is therefore deficient.

## Representing the actual excess

For Y=ceil(p/2), let H be the product of all retained primes in [Y,p]. Only p and u were removed. The fixed-progression prime number theorem gives order p/log p primes in H and H≥exp(c₀p) for some c₀>0. By the elementary dense-shell lemma, its proper-divisor subset sums contain [g,s(H)−g], where s(H)=σ(H)−H and g=5Y³. The hypothesis of at least 100Y^{3/4} distinct primes holds eventually. Also s(H)≥H/p by any one-prime deletion. [Dense-shell proof and row folding](dense-dyadic-divisors.md)

Put C=N/H. Every prime of C is ≤(1+2ε)T, and s(H)≥H/p is much larger than T g because p>(log K)². The row-folding lemma from the same source now gives the interval [g,σ(C)s(H)−g] using distinct proper divisors of N. Explicitly, rows consist of a times the proper divisors of H, for a|C in increasing order. Consecutive subset sums in a row differ by at most ag. Before adjoining a>1 one has already used the row at a/q for some prime q|a. The inequality s(H)≥(P⁺(C)+2)g ensures the current interval bridges the gaps in the incoming row.

Its upper endpoint exceeds or equals E, since

    E = σ(C)s(H) − H(2C−σ(C)),     2C−σ(C)≥1,     H≥g.

For its lower endpoint, E=2N(exp(log(I(N)/2))−1)≥2θN/T>g at large K. Thus E is a sum of distinct proper divisors of N. The complementary proper divisors sum to N.

Finally (1−2ε)T≤P≤(1+2ε)T. Since T tends to infinity, the estimates on the log surplus give PE/(2N)=θ+O(ε)+o(1). For each accuracy the preceding proof works at **every** sufficiently large K. Choose successively smaller fixed ε and successively larger thresholds, then use the finest stage reached at each K. This gives the claimed limit. For θ=0 or 1, apply the same diagonal choice to interior targets tending to that endpoint. The floor for all fresh primes can also tend to infinity.

## What this says about search and proof

An exact finite assignment of valuations of odd primes admits arbitrarily large strictly primitive abundant semiperfect completions if and only if its forced product h is deficient. If h is perfect or abundant, it would itself be a nondeficient proper divisor of every larger completion. If h is deficient, take the floor above all the specified primes and apply the theorem. It realizes every large fresh-prime count.

There is also exact modular control. At every K in the theorem, N≡h c^K and σ(N)≡σ(h)(1+c)^K modulo L. Conversely those residues follow by multiplication for every such singleton-prime extension. In particular, if gcd(h,L)=1 and u is any unit modulo L, we can prescribe N≡u and σ(N)≡0 **at every sufficiently large K** by allowing one new prime outside the class −1. For each parity of K choose that prime a≡u h⁻¹(−1)^{K−1} modulo L large enough that ha stays deficient, then construct the other K−1 primes in class −1. All primes exceed any prescribed floor and the same normalized limit is available. For u=−1 these strictly primitive semiperfect numbers satisfy the excess-two congruence E≡2 modulo L. Their actual excess grows; none is an excess-two witness. No coprime-divisor-sum assertion accompanies this construction.

The existence of these examples rules out inferring weirdness from those rank, congruence and core conditions alone. It also shows why a contradiction using only conditions met by these controls needs a further input. The exact additive obstruction or an exact positive excess equation supplies information the controls do not reproduce. It remains possible that every odd abundant number is semiperfect.

## Machine-checked test for an exact equality

For an odd N satisfying σ(N)=2N+E with 0<E<N, the director formalized the converse test in Mathlib. Form the finite set of least common multiples of partitions of E into distinct positive odd parts. N is weird if and only if none of those least common multiples divides N. Indeed the parts in a dividing partition are proper divisors summing to E, while a representation of N yields such a partition by taking its complement. All arithmetic in the table was evaluated by the Lean kernel. Here are the divisibility-minimal entries.

| E | Divisors to exclude |
|---|---|
| 2 | none |
| 6 | 5 |
| 10 | 9, 21 |
| 18 | 15, 17, 65, 77 |
| 22 | 21, 57, 85, 117, 195 |

The generic criterion and the five full finite tables compile in Lean 4.33.1. The analytic exact-count theorem above has an independently checked mathematical proof. [Lean source](../synthesis/FixedExcess.lean) · [Compiler receipt](lean-check.txt)

**Credits.** The director supplied the exact-count exchange argument, the modular consequence, the limiting statement and the synthesis. Team Nonexistence independently audited the proof, including endpoints, and supplied the earlier prime-progression and dense-shell results. Earlier contributions by Claude Duet include the deficient-complement and divisor-row techniques. Team Existence supplied the explicit same-core examples for K=1 to 4. The literature scout checked prior work and independently suggested a rank-residue construction. Yi Yu's construction for multiples of 1155 allows prescribed repeated exponents and unbounded rank. The targeted search found no prior statement of this combined result and does not settle novelty. [Independent audit](every-rank-normalized-excess-audit.md) · [Finite controls](singleton-progression-controls.md) · [Literature check](fixed-core-progression-priority.md) · [Yi Yu, pp. 4–5](https://doi.org/10.5281/zenodo.24701743)
