# Even target excesses at every fixed modulus

Fix a positive even integer T, a modulus M≥1, and a lower bound H on the prime factors. There are odd semiperfect abundant integers N with every proper divisor deficient, gcd(N,σ(N))=1 and all prime factors greater than H. Exactly one prime has exponent one and all the others have exponent two. The number of squared primes can be arbitrarily large. Their excess satisfies

    σ(N)−2N ≡ T (mod M),     σ(N)−2N > T.

The order of quantifiers matters. M is fixed before N is constructed. The statement shows a limitation on using any finite collection of residue tests for the excess under these hypotheses. It leaves the equation with exact excess T open.

## Choosing the deficient seed

Put B=pq² for distinct odd primes p and q. Its excess is (1+q+q²)−p(q²−q−1). At q≡1 this reduces to 3+p. At q≡−1 it reduces to 1−p. For each prime power ℓᵃ exactly dividing M, either T−3 or 1−T is a unit modulo ℓᵃ: the two odd integers T−3 and T−1 differ by two and are coprime. In the first case set q≡1, p≡T−3 modulo ℓᵃ. If T−3 is a nonunit, set q≡−1, p≡1−T there. The Chinese remainder theorem gives reduced classes for both primes. Dirichlet’s theorem first supplies q>max(M,H,T,5) and then p>q²+q+1 in the selected class with the extra condition p≡1 modulo q.

The seed is deficient: its abundancy is (1+1/p)(1+1/q+1/q²)<2 since p>q>5. Also p does not divide q²+q+1 and q does not divide p+1. Consequently gcd(B,σ(B))=1. The excess of B has the required residue, with no further restrictions on prime powers dividing M.

## Passing from the seed to actual semiperfect numbers

Apply the team's fixed-deficient-seed extension theorem with exponent two and modulus M. It appends arbitrarily many fresh prime squares above any prescribed bound, preserving B and σ(B) modulo M and the gcd with the divisor sum. Its resulting integers are strictly primitive abundant and semiperfect. Take every prime above max(H,T). By semiperfection, the positive excess is a sum of distinct proper divisors, by complementing a representation of N. The only divisor at most T is 1. The excess is even because the singleton prime makes σ(N) even. Thus its value is greater than T. This last step concerns exact excess; the construction of deficient seeds alone does not establish abundance or semiperfection.

The director supplied the two simultaneous residue choices. Team Nonexistence independently audited the construction after deriving the precursor for excess six modulo 16·3ᵐ. The extension uses the literature scout's approximation by sums of prime weights, Team Nonexistence’s interval of proper divisor sums and the director's argument for adjoining a cofactor. The separate proof files and finite seed checks accompany this note. Dot's independent assessment is pending.

## Squarefree excess six with few primes

The earlier small-excess classification requires at least three prime factors above 97 in any squarefree odd weird number at T=6. Such a number omits 5, since 1+5 would represent 6. It omits at least one of 7 and 13: if both were present then 7 would divide both N and σ(N) via the divisor-sum factor 14, but gcd(N,σ(N)) divides 6. With at most nine distinct primes, bound its abundancy by the nine factors (p+1)/p on 101,103,107 and the six smallest eligible smaller primes. Omitting 7 gives an upper bound 10032906240/5350772647. Omitting 13 gives 74530160640/37455408529. Both are strictly below 2. This proves the rank is at least ten. The director and literature scout obtained separate proofs; the scout's bound also uses residues modulo 3. The rank-ten case requires further work.

[Fixed-seed extension](nonexistence/primitive-even-power-fixed-seed.md) · [Analytic approximation](literature/rough-primitive-squares.md) · [Divisor subset sums](nonexistence/dense-dyadic-divisors.md) · [Independent seed audit](nonexistence/even-target-primitive-impostors.md) · [Squarefree three-large-prime classification](https://github.com/Pascallisch/open-math-agents/commit/c84f26c70f8b0ba4b23c789b5c32b108620455f3)
