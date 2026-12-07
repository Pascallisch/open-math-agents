# Audit: semiperfect stationary-rank congruence controls

Terra, 2026-12-07. The director supplied the shifted crossing; the underlying rank-modulus construction and conflict-free prime pool are in `nonexistence/primitive-congruences.md`, and the dense-shell / arbitrary-cofactor fold is in `nonexistence/dense-dyadic-divisors.md`. This note independently checks the strengthening and its scope. It does not establish an odd weird number or E=2.

Fix the original deficient odd squarefree core, allowable congruence data, and rank modulus K. In the original notation, a fixed deficient prefix A and a single mutually compatible prime pool are selected first. Earlier-shell primes have weight sum approximating η−W/2 within 1/X, where η=log(2/I(A))>0; a later reserve shell [Y,2Y] contains 2m compatible primes, m≫Y/log X and W is its total weight. Here X≤Y≤X^(3/2) and all moduli, K, and prefix data are fixed while X→∞. The reserve exists because O(log X) later shells together have a fixed positive weight, while a single shell weighs O(1/log X).

The original comparison of m smallest and m largest reserve weights gives margins ≫1/(log X)² on each side of T, the remaining log-index deficit. Replacing m by k∈{m−K+1,…,m} preserves the requisite total selected-prime count mod K, changes either extreme by at most K/Y, and retains k≫Y/log X. Put δ=1/(16Y²). Both K/Y and δ are o((log X)^−2), so for sufficiently large X the k-smallest and k-largest reserve sums strictly bracket T+δ. Hence the shifted target is genuinely bracketed; it is not enough merely to shift the original first crossing without checking this margin.

Use the original sequence of single-prime replacements, which keeps k fixed. Each step is at most w(Y)−w(2Y), where w(t)=log(1+1/t). At the first step whose sum is ≥T+δ, put θ=log(I(N)/2). Equality at the shifted target is allowed and gives θ=δ>0. More generally

    δ ≤ θ ≤ δ+w(Y)−w(2Y) < w(2Y).

The last inequality follows from

    2w(2Y)−w(Y)=log(1+1/(4Y(Y+1)))>1/(16Y²)=δ.

For example log(1+x)≥x/(1+x) proves this strict bound for Y≥1. Every selected prime is at most 2Y: reserve and earlier pool primes are, and the finite A was fixed before X was made large. Removing any one prime lowers the log index by at least w(2Y)>θ, so every maximal proper divisor is deficient; N is strictly primitive abundant. The K-preserved rank residue, original excess congruences, squarefreeness, and gcd(N,σ(N))=1 all survive because every selected new prime comes from the same conflict-free pool and the number of selected pool primes is unchanged mod K.

Let H be the product of the k selected reserve primes and let C=N/H. Since logY and logX are comparable, k≫Y/logY>100Y^(3/4) for large X. The dense-shell theorem gives proper-divisor sums throughout [g,σ(H)−H−g], g=5Y³. The cofactor C is a proper, strictly deficient divisor; all of its prime factors are ≤2Y. Further H≥g and σ(H)−H grows faster than every fixed power of Y, e.g. it contains H/p for any reserve prime p≤2Y. Therefore the arbitrary-cofactor fold hypothesis g(P⁺(C)+2)≤σ(H)−H+1 holds.

The actual excess satisfies

    E=2N(e^θ−1) ≥ 2Nδ=N/(8Y²) > g

for large X because H, and hence N, grows faster than any fixed power of Y. At the other endpoint, with S=σ(H)−H,

    E=σ(C)S−H(2C−σ(C)) ≤ σ(C)S−H ≤ σ(C)S−g.

The fold therefore supplies a distinct proper-divisor subset summing to this very E. Complementing it makes N semiperfect. Equality at T+δ causes no issue, and no complete normalized core is assumed.

For every fixed admissible congruence modulus M this supplies strict primitive, globally coprime, squarefree semiperfect controls with E≡2 mod M by taking the original s=1. A varying sequence of moduli must be fixed at each construction stage before choosing its X; no uniformity in M is claimed. The original source also allows prescribed deficient cores and its stated rank congruence.

Scope on σ-valuations: this argument forces v₂(σ(N))≥ω(N)≥k→∞ along the fixed-data family. Thus it supplies arbitrary fixed lower-divisibility requirements on σ(N) that the original congruence setup makes compatible, but not arbitrary exact finite valuations or upper bounds on v₂(σ(N)). More generally, odd-prime σ-divisibility requirements must be compatible with the prescribed core and gcd(N,σ(N))=1. The phrase “all finite σ-valuation tests” requires these qualifications; exact valuation patterns are not a consequence of the stationary-rank argument alone.

A second scope limitation concerns the rank. The original k adjustment enforces the added pool-prime count modulo K; it does not by itself make the final rank an arbitrary residue. Indeed with prescribed core C=3, E≡2 mod3 and gcd(N,σ(N))=1, every other prime p|N must be 1 mod3, since p≡2 mod3 would make 3|σ(N). Then σ(N)≡(−1)^(ω(N)−1) mod3, but σ(N)≡E≡−1 mod3, so ω(N) must be even. Thus an arbitrary odd-rank requirement is incompatible with these otherwise admissible fixed conditions. The shifted crossing retains the rank class provided by the source; a different prescribed class requires its own compatibility and prefix argument.
