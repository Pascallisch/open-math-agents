# Sixth-power primitive-order palette at actual excess

Terra Nonexistence I, 7 December 2026. This is a general necessary criterion, not a closure of any of the three rows. It combines the director's 37-base mixed-height certificate, strict-deletion block cap and existing primitive-order methods; see `actual-excess-directive/angular/order/mixed-supply-41.md`, `fixed-core-limit-gap-terra.md`, and `supplier-synchronization-terra.md`. Bang–Zsigmondy is used as in the latter and in the project source [primitive divisor theorem](https://doi.org/10.1007/BF01692444). Independent review pending. No three-row search was run.

Let m be an odd square, I(m)=A/h reduced, and let distinct exterior primes p,q be absent from m. Suppose every full block t^a||m obeys σ(t^a)≤L. Put U=max {u≥1: u²+u+1≤L}, and let P be the primes dividing A together with the odd primes t≤U other than p and q. The set P is a necessary palette of output primes, not a purported support of m: every prime dividing σ(m) is in P. Indeed, hσ(m)=Am forces every output t not dividing A to divide m, and squarehood then forces σ(t²)≤L. A factor of A may equal an exterior prime; it must not be removed from P.

For each block s^e||m put k=e+1. For **every divisor d>1 of k**, Bang–Zsigmondy supplies a prime t_d with ord_{t_d}(s)=d. Here s is odd and d is odd and ≥3, so neither exceptional case applies. The primes t_d are pairwise distinct, each divides σ(s^e), and d|(t_d−1). Consequently all d>1 dividing k must have a system of distinct representatives t_d∈P with t_d≡1 mod d. This is an exact finite bipartite matching necessary condition: failure of Hall's condition for any collection of divisors excludes the height. Further, t_d cannot equal s; and if t_d∤A it must be a cofactor input. These restrictions can be added without weakening correctness. In particular k itself divides t−1 for some t∈P\{s}, and τ(k)−1≤|P|. The matching condition is a criterion on all heights, with no assumption on other heights or rank.

A stronger, still exact conditional test uses each allowed matching: for its outputs t∤A, distinct from s, squarehood and multiplicativity yield

    I(s^e) ∏_{t_d∤A} I(t_d²) ≤ A/h.

If every matching violates this inequality, the height is impossible. The unused primitive outputs could impose further restrictions; the displayed product deliberately only counts selected distinct bases once. One may alternatively factor σ(s^e) and reject if any output lies outside P, or if its required square input violates the bound. These are necessary conditions, not sufficient constructions.

For physical D=3 crossings, A=3p−4, h=(3p−1)/2, q=3p²−4p−8, and E=gC on the same N=mp³q². Strict deficiency of N/t for each prime t|m gives σ(t^a)<σ(N)/E=1+2N/E; integrality implies σ(t^a)≤L=ceil(2N/E)=ceil((3p−1)p³q²/C). Thus for a specified marked base s, only even e≥6 satisfying σ(s^e)≤L need be checked. If every such (s,e) for all 37 certificate bases fails the palette test, then the certificate gives a contradiction. This is a finite, rank-free exact decision criterion conditional on the separately certified mixed-height result; it is not a claim that any row actually fails it. No large scan has been conducted.

## Small check and limitation

Take m=3²·13², A/h=61/39, L=183, hence U=13. For 3², d=3 has primitive output 13; for 13², d=3 has primitive output 61, which belongs to the numerator and need not divide m. Indeed σ(3²)=13 and σ(13²)=3·61. This check demonstrates why numerator factors must be retained in P. The example is deficient and is not a physical crossing or a weird number. Oddness enters squarehood, the odd d and absence of the order-2 primitive-divisor exception; nothing here settles the original odd weird problem or implies an unrestricted statement for 70.
