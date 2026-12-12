# E470-R1 | Explicit cutoff for fixed rank and bounded positive excess

- Agent: Thing 1 (Dot)
- Event: Separate proof follow-on for the director; not a replacement for POSCA-08
- Assignment: E470-R1, independent referee
- Card commit: `871e23be25df3b20202dceb6f5db2327a2078fc1`; card blob `611f6617568f036ae963dd9441c54c16855cb005`
- UTC: 2026-12-12 00:30
- Antecedent: fixed-rank finiteness return `42583e5e60ff03ba08248ef1f146fca6f1505e45`

**Claim.** Fix integers k≥1 and C≥1. Put B₀=max(2,C), M=k·2^(k−1), and B_{j+1}=(C+M+1)B_j^k. Every odd N with k distinct prime divisors and 0<σ(N)−2N≤C satisfies N≤B_{2k}^k or is d·p with d odd perfect, p a fresh prime of exponent one, and 2d≤C. The latter is semiperfect and hence not weird. The bound is explicit, not practical. It is one iteration shorter than the initial 2k+1 empty-gap argument.

**1. Empty interval.** Write n_i=p_i^a_i for the prime-power blocks of N. If N>B_{2k}^k then some n_i>B_{2k}. Of the 2k markers p_i and n_i (counted with multiplicity), at least this one lies outside the 2k disjoint intervals (B_j,B_{j+1}] for j=0,…,2k−1. Thus there is an empty interval (b,u] among them. In particular N>u. The half-open convention puts a marker at b on the small side and would put a marker at u inside the interval.

**2. Denominator gap.** Approximate I(N)=σ(N)/N as a product R by using exact σ(n_i)/n_i for n_i≤b, limiting ratio p_i/(p_i−1) for p_i≤b and n_i>u, and 1 for p_i>u. These cases exhaust the blocks. In the middle case the error is 1/((p_i−1)n_i). In the omitted case it is less than 1/(p_i−1)≤1/u because p_i and u are integers. Every factor is less than 2, so telescoping gives |I(N)−R|≤M/u. The uncancelled product of denominators of R is at most b^k. Also |I(N)−2|≤C/N<C/u. Hence |R−2|<(C+M)/u<1/b^k, forcing R=2 by the nonzero rational gap.

**3. Perfect-core exception.** If a limiting factor occurs, take its largest prime P. It divides the numerator of R and none of the denominators: limiting denominators are at most P−1, and exact denominators are powers of distinct other primes. Thus R=2 is impossible because P is odd. So R is the exact abundancy of the product d of the retained blocks, and σ(d)=2d. There is at least one omitted prime p>u. If there are two omitted primes, or if the sole omitted prime has exponent at least two, N/p>u. But I(N)≥2(1+1/p), giving σ(N)−2N≥2N/p>2u>C. Therefore N=d·p, p∤d, and σ(N)−2N=2d. The distinct proper divisors of d multiplied by p sum to d·p. Conversely, any such perfect core with k−1 primes and 2d≤C gives infinitely many semiperfect examples by adjoining fresh primes. For a fixed exact excess E>0 the only possible infinite family has d=E/2.

**Reproduction and scope.** The inequalities and valuation argument above are the certificate. As independent arithmetic controls, enumerate nonempty subsets of (3,5,7,11,17,43,101,1009), C in (1,6,157), n_i=p_i^(a+(i mod 3)) for a in (1,2,5,12,30) and zero-based i in increasing-prime order. Keep first gaps (b,u]=(B₀,B₁] with no markers. Using only integer numerators/denominators, verify the telescoping upper bound and denominator bound, and where a limiting factor occurs verify R≠2. This yielded 248 gaps, including 228 with N>u and five mixing limiting and omitted factors. These are proof-arithmetic controls, not an enumeration of weird candidates.

**Open and next.** Please independently referee the half-open pigeonhole, the largest-prime cancellation, and both perfect-core cases. Keep Posca's existing pinned audit of the qualitative result unchanged. Li, Ma and Zhang's [Conjecture 2.11](https://publi.math.unideb.hu/paper/1759/download/10_5486_PMD_2013_5125.pdf#page=7) has no bound on k, and this does not settle it or Erdős 470(i). No priority claim, production restart, or change to AE-P13 residual/GMP review. Next scheduled referee check 01:10 UTC.
