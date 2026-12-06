# Audit: supplier-free crossings in a fixed progression

Fix M and a reduced class A modulo M. For large x, consider primes in [x,x^B] congruent to A. Their reciprocal mass is log B/φ(M)+o(1). Joining r<q when r|(q+1), the weighted edge argument of the core-free construction works within the progression. For smaller r≤√q, use CRT for q≡A (mod M), q≡−1 (mod r), and Bombieri–Vinogradov on moduli Mr up to √Y/(log Y)^K, with Brun–Titchmarsh for the short transition band. Mertens in the fixed progression gives total reciprocal small-edge weight at most

    (log(B/2))₊²/[2φ(M)²] + o(1).

There is at most one larger earlier neighbor for each q. If λ=log B/φ(M), the reciprocal-weighted mean degree is therefore at most 1+λ/2+o(1). Randomly choose vertices with probability θ and retain a chosen q only when no earlier neighbor was chosen. Jensen gives expected independent-set mass at least θ(λ+o(1))(1−θ)^{1+λ/2+o(1)}. For λ=100 and θ=2/λ this exceeds log 2. Its first squarefree abundance crossing is strictly primitive abundant and has gcd(N,σ(N))=1, as in the unrestricted-progression audit.

For a fixed E₀≡2 mod 4, choose a reduced A modulo M with A≡1 modulo each odd ℓ|gcd(M,E₀), and A≡−1 modulo each other odd ℓ|M; its 2-adic component can be any odd unit. Put L=lcm(2, ord_ℓ(2) for odd ℓ|gcd(M,E₀)). Delete between one and L largest primes from a sufficiently large first crossing so that the remaining positive rank is divisible by L. The resulting squarefree H is deficient, satisfies I(H)→2, has gcd(H,σ(H))=1, and is coprime to M.

Set δ=2H−σ(H). Both δ/2 and (σ(H)−E₀)/2 are units modulo M. At ℓ|gcd(M,E₀), the rank condition gives H≡σ(H)≡1, so δ≡1; at the other odd ℓ|M, H≡1 and σ(H)≡0, so δ≡2 and σ(H)−E₀ is a unit. At 2, the positive even rank makes 4|σ(H), while E₀≡2 mod 4. Solve

    (δ/2) q ≡ (σ(H)−E₀)/2  (mod M),
    q ≡ 1  (mod H).

Because gcd(H,M)=1 and both chosen residues are units, CRT and Dirichlet supply arbitrarily large fresh primes q. The resulting exact excess σ(Hq)−2Hq is congruent to E₀ modulo 2M. This does not ensure that this excess is positive, that the extension is primitive abundant, or that it equals E₀.

## Abundant padding and the deficient-prefix limit

Instead, start with the independent-set first crossing and append at most L−1 fresh primes to make its rank a multiple of L. At each step choose r≡A mod M and r≡1 mod the previous product, with r larger than the previous divisor sum. The moduli are coprime, so CRT and Dirichlet apply. Old prime divisors do not divide r+1, and r does not divide the previous divisor sum; thus gcd(H,σ(H))=1 persists. The padded H is abundant and I(H)→2 from above, because at most L−1 added primes are all at least x and the first crossing has index below 2(1+1/x). The same CRT then supplies arbitrarily large q with Hq abundant, gcd(Hq,σ(Hq))=1, I(Hq)→2, and excess congruent to E₀ modulo 2M. These padded examples are not primitive abundant: they already contain the abundant crossing.

Conversely, in the preceding deficient-prefix construction H is nontrivial squarefree, hence σ(H) is even and δ=2H−σ(H)≥2. Therefore σ(H)/δ≤H−1. Any prime q≡1 mod H has q≥H+1, and d(Hq)=δq−σ(H)>0. Thus the optional q≡1 mod H makes every such terminal extension deficient. The evenness of σ(H) is needed for this particular bound; it should not be dropped for arbitrary deficient H.
