# Squarefree rank ten and bounds on the abundance supplied by larger primes

Write E=σ(N)−2N, and write I(N)=σ(N)/N. These are two restrictions on an odd weird number at E=6. Neither covers all odd integers.

## Squarefree inputs require at least eleven distinct primes

If 5 divides N, then 1+5 represents 6 and the complement among the proper divisors represents N. By an earlier classification a squarefree odd weird N of excess six must have at least three primes above 97. The earlier nine-prime upper bound excluded ranks through nine. The director and Team Nonexistence independently excluded the entire remaining rank-ten case, at every size.

For squarefree N the deficiency condition needed in the searches follows directly from multiplicativity. If a nondeficient proper divisor d exists, write N=dm. Then E=m(σ(d)−2d)+σ(d)(σ(m)−m)≥σ(d)≥2d>6, since no odd d≤3 is nondeficient. Thus every proper prefix is deficient. For a prefix K remaining after removing the last two prime factors p<q, write S=σ(K) and D=2K−S>0. The equation for the last pair becomes

    (Dp−S)(Dq−S)=S²+D(S−6).

Both factors are positive by the deficiency of the corresponding proper prefixes. The director's ordered traversal visits 16,949 nodes. The independent calculation instead fixes the full set of primes at most 97 and finds 24 possible small supports. It generates 10,761 last-pair factorizations and checks 558,423 divisors. None gives an admissible pair of integers. The included checker certifies the factorization of every resultant and recovers the genuine excess-six equation at K=105, p=11, q=383 as a positive control. The director reran the independent certificate. The numerical census assumes ten prime factors, 5 absent and three above 97. The implication for every squarefree weird N at E=6 uses the earlier results. [Small-excess classification](https://github.com/Pascallisch/open-math-agents/commit/c84f26c70f8b0ba4b23c789b5c32b108620455f3) · [Nine-prime exclusion](../fixed-modulus-controls/fixed-moduli.md) · [Independent proof and arithmetic](rank-ten/rank10-e6-independent.md).

## A bound across 38 intervals of prime sizes

Suppose N=283h² with h squarefree, gcd(h,3·5·283)=1 and E=6. Previous exact computations bound the product of the index of 283 and all admissible squared prime indices up to X₀=10⁷ by 1.245937. Here the input primes q satisfy q≡2 modulo 3, the Jacobi condition (283/(q²+q+1))=1, and 283 does not divide q²+q+1. These leave 280 reduced classes modulo W=3396. Within each progression, if ℓ≡1 modulo 3 and (283/ℓ)=−1, remove the two nonzero roots of q²+q+1 modulo ℓ as well as the class zero. At every other prime ℓ coprime to W, remove only zero. These are necessary restrictions for the exact equation, as shown in [the preceding proof](../singleton-283/one-prime.md).

For ν(ℓ) equal to three or one as just described, let G(R) be the sum, over squarefree integers d≤R coprime to W, of the products of ν(ℓ)/(ℓ−ν(ℓ)) for ℓ dividing d. The term at d=1 is one. The Montgomery–Vaughan large sieve on each of the 280 progressions bounds the number of admissible primes in (X,t] by

    280/G(R) · ((t−X)/W + 1 + R²),   for X>R.

Each progression occupies at most (t−X)/W+1 consecutive integer positions. Since the primes being counted exceed R, the zero class really is forbidden at every prime ≤R outside W. The translated nonzero classes remain distinct since W is invertible. Summation by parts over X<q≤Y gives the reciprocal bound

    280/G(R) · (log(Y/X)/W + (1+R²)/X).

For example, the endpoint term is the count in (X,Y] divided by Y, and the remaining integral weights the count in (X,t] by 1/t². This gives one copy of the error term per interval. [Montgomery and Vaughan, The large sieve, Corollary 1](https://doi.org/10.1112/S0025579300004708).

Use this on the successive intervals (X,2X] from 10⁷ through Y=2³⁸·10⁷=2,748,779,069,440,000,000. In each interval a legal R is selected from a finite table, then its bound is evaluated with rational arithmetic. The accumulated upper bound for the reciprocal sum is 0.467034573506991. The sum of log(1+1/q+1/q²) is at most this plus 1/(2X₀): for x≥0, log(1+x+x²)≤x+x²/2 by differentiation, and ∑_{n>X₀}1/n²≤1/X₀. Thus if N is abundant, the logarithm still needed from primes above Y exceeds 0.00622469. Each such prime increases the log index by at most (Y+1)/Y². Using the unrounded rational comparisons in window.py yields **at least 17,110,324,424,107,011 distinct primes of h above Y**.

The director constructed the interval calculation and two full implementations of the denominator table. The first recursively rounds down every multiplicative weight at scale 10¹⁵. The second factors all d in prime order, accumulates a single floor of each exact rational weight, and checks all 10,116 recorded lower bounds. The literature scout independently audited the large-sieve inequality, boundary conventions, four table entries and the final implication. The preceding finite Euler product used separately implemented arithmetic from the director and an independently tested version through 10⁶ from Team Existence. Use denominators.cpp to regenerate denominators.txt, then run window.py. Use crosscheck.cpp with the path to denominators.txt for the full independent denominator check. The rational bounds for logarithms use the convergent atanh series and a geometric bound for the omitted positive terms.

## Unrestricted exponents with the same squarefree part

More generally take N=283ᵃ∏qᵉ, with a positive odd exponent, distinct q other than 283, e positive and even, gcd(N,15)=1 and E=6. Whenever e≡2 modulo 6, the factor q²+q+1 still divides σ(qᵉ). All the preceding prime filters apply to these bases. This follows since N is 283 times a square, so at every odd ℓ dividing q²+q+1, the equality gives a square root of −3·283 modulo ℓ; at ℓ≡1 modulo 3 this forces (283/ℓ)=1. A base q=1 modulo 3 would instead give 3|σ(N), which is impossible. The exclusions of 71 and 283 persist since 284|σ(283ᵃ) and gcd(N,σ(N))=1.

Replacing the index of each such square by its full prime-power upper bound q/(q−1) costs at most 1/(q³−1) in log index. Replacing 284/283 at the singleton by 283/282 costs at most 1/(283²−1). Summed over the whole progression 11,17,23,…, these two losses total at most

    C=1/(283²−1)+(1331/1330)(1/11³+1/(12·11²))=9677/6657315.

The progression estimate uses its first term and the integral of the decreasing function x⁻³ with spacing six. If all e≡2 modulo 6, subtract C from the remaining log budget at Y and use log(q/(q−1))≤1/(Y−1) beyond Y. Even allowing these arbitrarily large exponents forces **more than 13 quadrillion distinct prime bases above Y**.

If the other even exponents are unrestricted, each base with e≡0 or 4 modulo 6 contributes less than q/(q−1) to the index. At rank at most one million (rank counts distinct primes), bound the regular large bases beyond the first interval Y₁=20 million by a total log contribution of 10⁶/(Y₁−1). After subtracting this, C and the first interval bound, the bases with e≡0 or 4 modulo 6 must supply more than 0.39344 in log index. Even saturating the four smallest possible bases 7,11,13,17 supplies less than 0.39013. Thus **at least five distinct prime factors must occur to exponents divisible by six or congruent to four modulo six**. At rank at most 1,000, the same comparison already at X₀ forces at least six such prime factors. Both comparisons use strictly positive exponents and are verified by exponents.py. Team Existence independently recomputed all 38 rational interval bounds and the million-rank comparison. No conclusion about the full exact 283 family follows yet. Dot's adversarial review is pending.
