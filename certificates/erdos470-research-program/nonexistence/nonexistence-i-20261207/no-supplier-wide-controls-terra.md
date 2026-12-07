# No-supplier abundance: wide families and a complete-core control

7 December 2026. The coloring method and divergent compatible extensions are from the project's `coprime-extension.md`. Its previous exact-E congruence and sparse semiperfect controls appear in `primitive-congruences.md` and `coprime-sparse-countercontrol.md`. The fixed-core variant below preserves only exterior coprimality and allows a core sharing factors with its divisor sum. It is a conditional mathematical construction, not an odd weird example; independent review remains outstanding.

## Arbitrary-rank primitive abundance on any fixed deficient core

Let K be any fixed positive odd deficient integer. For every prescribed lower bound q₀ there is a squarefree product T of new odd primes, all exceeding q₀, with N=KT strictly primitive abundant and

    gcd(T,σ(N))=gcd(T,E)=1,  E=σ(N)−2N>0.                   (1)

As q=P⁻(T) tends to infinity, the rank r=ω(T) tends to infinity and, with ρ=2/I(K)>1,

    P⁺(T) ≥ q^{ρ−o(1)}.                                        (2)

In particular the multiplicative prime span grows without bound. If D=2K−σ(K)|K, then E=De and gcd(T,e)=1 at the actual positive excess. If that K has the complete normalized divisor row, this construction uses it unchanged. No upper bound e≤qS, lower bound e>S, or semiperfection assertion is made for the resulting family.

**Proof.** Take all new primes above σ(K), K, q₀ and a fixed threshold making each core deletion safe. At a deficient prefix KT₀, where T₀ is the product of the exterior primes already selected, eligible new primes x avoid x≡−1 mod p for each p|T₀. Their relative density among primes is

    δ=∏_{p|T₀}(p−2)/(p−1) ≥ 1/[3 I(T₀)] > 1/6.

The first bound follows from the elementary telescoping product ∏_{n=3}^m (n−2)(n+1)/[n(n−1)]→1/3; I(T₀)<2/I(K)≤2. For each fixed T₀ the prime number theorem in its finitely many fixed residue progressions yields eligible reciprocal mass ≥δ log(3/2)/2 in a sufficiently remote interval [X,X^{3/2}]. Choose X larger than the entire prefix and large enough that X^{3/2}+1<X². Draw an edge from an earlier selected prime p to a later selected prime x when p|x+1. Every later vertex has at most one earlier neighbor, so this graph is a forest and two-colorable. One color is independent and retains at least half the reciprocal mass. Appending its primes in increasing order preserves the absence of any new exterior base from all divisor-sum outputs. Repeating supplies a uniform positive increment in log I(T₀) per completed batch, so a first crossing of two must occur.

Choose q₀>σ(K)/(2K−σ(K)); then a one-exterior-prime prefix is deficient. Every prefix with at least two new singleton primes has σ divisible by 4, so it cannot be odd perfect. The prefix immediately before first abundance is therefore strictly deficient. Deleting any exterior prime reduces the index at least as much as deleting the last (largest) selected prime, so every such deletion is deficient. For each core prime r|K, the fixed ratio I(K/r)/I(K) is below one; the crossing index is less than 2(1+1/q₀), so sufficiently large q₀ makes each core deletion deficient too. These maximal deletions imply all proper divisors are deficient. Because every new base is larger than σ(K), no such base divides σ(K), and the edge avoidance excludes it from all other exterior outputs. This proves (1) for the actual E.

Since I(T)>ρ, log I(T)>log ρ and each singleton contributes at most 1/q, so r>q log ρ. Applying prime Mertens only to the set of all primes between q and P⁺(T), not assuming density for the selected subsequence, gives (2). The construction's crossing may have very large absolute E: the exact size and possible semiperfection are not controlled by the no-supplier property.

## Exact complete-core primitive abundant control with e>S

Take

    K=3003²=9018009,  σ(K)=18035199,  D=819,  S=22021,
    T=44029·44041,    N=17486651614132701,
    E=270517338=819·330302,  e=330302.

Both exterior factors are prime; the core and exterior supports are disjoint. A direct bitset check of all 81 full divisors of K confirms that every one of the 22022 multiples Dj, 0≤j≤S, is an actual subset sum. All six maximal proper prime deletions of N are strictly deficient, so N is strictly primitive abundant. Its actual excess obeys

    S<e<44029 S,    gcd(T,e)=gcd(T,E)=1.

Thus the complete normalized row, primitive abundance, e>S, e≤qS, and the full no-exterior-supplier conclusion all hold simultaneously. Nevertheless the input is semiperfect: the distinct proper divisors give the literal identity

    E=44041·5733 + σ(K)−3003−1911,

where 5733,3003,1911 are distinct divisors of K. The final term denotes the sum of every full divisor of K except 3003 and 1911; the first term is a different exterior row. This is a single genuine same-E control, not an infinite family in the range e>S, e≤qS. Here gcd(N,σ(N))=5733, so the statement is exterior coprimality, not global coprimality. [Exact verifier](check-coprime-complete-control-terra.py) checks primality, every deletion, the full digit row, gcd and the literal representation; no prior exhaustive worker was resumed.

## Exact small-E limitation and prior unbounded controls

The earlier `coprime-sparse-countercontrol.md` independently constructs globally coprime, squarefree, strictly primitive abundant **semiperfect** odd numbers of unbounded rank and unbounded least prime, with actual E in any specified fixed congruence class 2 mod m. Their actual E grows and, for K=1,S=1, necessarily E>q: E is positive even and a representation using proper divisors ≤q could only use 1 or q, both odd. Thus that genuine family does not meet e≤qS.

This distinction is structural. For K=1, an odd nonsquare abundant input with E≤q has even E<q, and the sole proper divisor no larger than E is 1. It is consequently odd weird. Producing an example in that small-E range would settle the underlying open problem. For nontrivial K the preceding explicit control shows the same range can instead be semiperfect. Neither unbounded family above asserts both e>S and e≤qS; controlling actual absolute excess simultaneously with the wide-span construction remains open.

The existing wide-tail supplier-rank theorem in `supply-at-unbounded-rank.md` requires ρ≥1/0.677+κ>1.477. It applies to K=1, where ρ=2. It cannot apply to a nontrivial odd normalized core: A=K/D is odd and at least 3, so ρ=1+1/(2A−1)≤6/5. Thus the present fixed-core wide counterfamily sits below the cited analytic threshold; extending that analytic gain to ρ approaching one remains a distinct open problem.
