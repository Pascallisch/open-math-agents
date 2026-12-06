# Audit: primitive congruence controls

Fix a modulus m and E₀≡2 mod 4. In the R245 tailored reduced class A, set λ=log B/φ(m)=100 and sample A-primes in [x,x^B] with probability θ=.02, other primes with a sufficiently small fixed probability η>0. Retain a sampled prime only if no earlier sampled r divides q+1. The retained set is independent in the supplier graph.

The R245 weighted bound gives average earlier A-degree at most 1+λ/2+o(1). The all-prime edge estimate D(Y)+π(Y)≪_B Y/log Y and partial summation give a finite O_{m,B}(1) reciprocal-weighted average for other earlier neighbors. Joint Jensen, with η sufficiently small, therefore leaves expected retained A-mass greater than log 2 by a fixed margin. Discarding the final interval [x^B/4,x^B] costs o(1) reciprocal mass.

For a fixed reduced residue class and fixed multiplicative mesh cell with endpoint Y, the all-prime edge bound and Jensen give expected retained count ≫_{m,B}Y/log Y. Changing the sampling variable at r changes that count by O(Y/r+1). The squared bounded differences sum to O(Y²/x), so McDiarmid gives failure probability at most exp(−c x/log²Y). A fixed fine mesh and a union bound over O(log x) cells give the needed lower count in every prescribed class and cell. The weighted A-mass has differences O(log x/r), giving the same type of concentration. Constants may be very small and depend on the fixed m,B and mesh.

Let P≤x^B/4 be the last prime in the first abundant retained A-prefix. Delete r∈[100L,101L−1] final primes to obtain deficient H₀ of rank divisible by the R245 integer L. A mesh cell inside [.99P,P] contains far more than 101L retained A-primes, so, for u=P log(2/I(H₀)),

    99L ≤ u ≤ 103L

for large x. Add K=120L retained A-primes in a fixed sufficiently narrow window around αP, where α=K/(u−1/4). Then 1.15<α<1.23 and their reciprocal contribution leaves H deficient with

    .24/P < log(2/I(H)) < .26/P,

while retaining rank divisible by L. The window may be chosen using a fixed fine mesh; its width P/(1000K) suffices.

As in R245, (2H−σ(H))/2 and (σ(H)−E₀)/2 are units modulo m. The corresponding terminal congruence therefore specifies a reduced class mod m. A mesh cell inside [2P,3P] contains a retained prime q in that class. Its index increment exceeds .26/P for large P, so Hq is abundant. Since q is its greatest prime and H is deficient, deleting q or any smaller prime leaves a deficient number: Hq is strictly primitive abundant. Independence gives gcd(Hq,σ(Hq))=1. Its exact excess is E₀ mod 2m and E/(Hq)=Θ(1/P); the support lies in [x,x^B]. This is a congruence control, not a claim that E=E₀ or that the constructed number is weird.

## Manuscript comparison and semiperfection

The subsequently available R246 manuscript uses the same argument. Its mesh intervals are inside the sampling range: P>2x and P≤x^B/4, while the added primes are below 1.24P and q≤3P. The terminal increment minus the saved log deficit is bounded above and below by positive constants divided by P, and q is comparable to P, proving E≍N/q.

Since log I(N)>log 2 and each prime is at least x, the number of factors is Ω(x), so N≥x^{c x}. Meanwhile q≤x^B. Therefore E≫N/q eventually exceeds the R240 bound O_B(q³ log p log log p) for a weird number with core H=1, polynomial spread and deficient deletion of its largest prime. All hypotheses of that conditional theorem hold here. Thus the constructed controls are semiperfect for large x. This deduction does not resolve the small-absolute-excess fringe.
