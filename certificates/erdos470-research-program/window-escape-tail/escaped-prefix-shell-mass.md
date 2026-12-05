# From escaped-prefix reciprocal mass to a dense shell

Let T be odd deficient, d=2T−σ(T)>0 and ρ=d/(2T). Let N=T·U be odd strictly primitive abundant with gcd(T,U)=1, and suppose every distinct prime base of U is at least p≥10. There is no bound on the number of bases, their exponents or the future largest prime. If

    p ρ^4 ≥ 700^4,

then some dyadic interval [Y,2Y), Y=2^j p, contains at least 100Y^(3/4) distinct prime bases of U.

Indeed, saturated indices and abundance imply

    I(T)>2∏_{r|U}(1−1/r) ≥ 2(1−Σ_{r|U}1/r),

so Σ_{r|U}1/r>ρ. If every dyadic shell were sparse, its total reciprocal mass would be strictly below

    100 p^(−1/4)/(1−2^(−1/4)) < 700 p^(−1/4) ≤ ρ,

contradiction. This uses only rational ρ and no prime-distribution theorem. Take M to be the product of the *complete* prime-power blocks in that dense shell, so gcd(M,N/M)=1. The existing `dense-dyadic-divisors.md` theorem gives the proper-M subset-sum interval [g,s−g], where g=5Y³ and s=σ(M)−M. Since M includes at least 100 prime bases in [Y,2Y], M≥Y^100 and s≥M/(2Y).

For the actual excess E=σ(N)−2N, direct use of this shell proves semiperfection only if

    g ≤ E ≤ s−g.

Both endpoints matter; density alone does not imply the upper one. A partial fold covers a larger interval without any assumption on the largest prime of N. Put A=N/M, and let B be the product of all complete prime-power blocks r^a||A satisfying (r+2)g≤s. Folding the proper-M divisor rows over divisors of B gives the actual proper-divisor interval

    [g, σ(B)s−g].

To check every row, list divisors a|B increasingly. For each a>1 choose any prime r|a; its divisor a/r was already included. Thus the sum C of preceding row multipliers is ≥a/r, and because s≥(r+2)g,

    sC−2g+1 ≥ ag+1.

The shifts from the proper M subset sums have maximum gap at most g, so the a-th row merges even at the final column. Coprimality of M and B makes row coins distinct; their M-components are proper, so all are proper divisors of N. Hence every weird candidate under the mass hypothesis satisfies the exact disjunction

    E < g   OR   E > σ(B)s−g.

If all prime bases of A satisfy the moderate condition, then B=A. Since A is a proper deficient divisor by strict primitivity, E=σ(A)s−M(2A−σ(A))≤σ(A)s−M≤σ(A)s−g, so only E<g remains. A convenient explicit sufficient condition for this full fold is Y^96≥10(P+2), where P=P⁺(N): the dense shell gives s≥Y^99/2, so s≥(P+2)5Y³. P must include primes already in T; it may be replaced by the maximum tail prime only if T is an increasing prime prefix.

The director's geometric summation removes the earlier dependence on the number of dyadic shells and on the future largest prime from the *existence* of a dense shell. The existing `global-excess-shell.md`, `last-dense-shell.md`, `literature/broad-narrow-shell.md`, and `dense-dyadic-divisors.md` already establish the dense-shell intervals, their proper cofactor folds and related lower-gap alternatives; this note's contribution is the explicit deficient-prefix reciprocal-mass trigger and the precise high-target alternative for a partial fold. It does not establish E≥g, constrain all high primes, or prove nonexistence.
