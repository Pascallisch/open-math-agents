# Relative abundance of a smallest odd weird number

Let σ(N) denote the sum of the positive divisors of N and let E=σ(N)−2N. An odd weird number is abundant and has no representation as a sum of distinct proper divisors. Call it primitive here if every proper divisor is deficient. A smallest odd weird number has this property. A perfect or semiperfect proper divisor gives a representation by scaling, and an abundant proper divisor without a representation would be a smaller odd weird number.

**Theorem.** For every sufficiently large primitive odd weird N, with absolute implied constants and natural logarithms,

    0 < E/N ≪ (log log N / log N)².

There are no restrictions on the primes, their number or their multiplicities. In particular the assertion would apply to the least odd weird number, if one exists, with an absolute constant adjusted for small N. The condition permits fixed positive excess. It gives neither a witness nor a proof of nonexistence.

**Deleting one prime.** Write X for the largest full prime power in N and X=pᵃ. Set V=N/X. Since N/p is deficient, multiplicativity yields

    E = σ(V) + p(σ(N/p)−2N/p) < σ(V) < 2N/X.

The second strict inequality holds for V=1 as well. G. L. Cohen proved this deletion estimate for general primitive α-abundant numbers in Theorem 1(ii), and gave an O(1/log N) upper bound for their relative excess in Theorem 7. The argument below uses weirdness to improve the asymptotic bound. [Cohen, *On primitive abundant numbers*, pp. 124–125, 131–132](https://doi.org/10.1017/S1446788700019819)

**Divisors made from a dense set of prime bases.** For dyadic Y consider the distinct primes dividing N in [Y,2Y), with count r. If r≥C₀√Y, the product H of their full prime powers has proper-divisor subset sums containing every integer in [g,S−g], where S=σ(H)−H and g≤C₁Y^(5/2) is a positive integer. The constants are absolute. The seed uses the arithmetic progression theorem of Szemerédi and Vu and distinct prime bases; extension to every proper divisor of H allows arbitrary powers. The construction is included here. [Shell proof](dense-shell-literature.md) · [Full divisor exchange argument](dense-dyadic-divisors.md) · [Szemerédi and Vu, Theorem 1.1](https://annals.math.princeton.edu/wp-content/uploads/annals-v163-n1-p01.pdf#page=2)

Suppose such a shell occurs with Y≥(log X)³. Then H≥Y^(C₀√Y). Since log X≤Y^(1/3), for sufficiently large Y this gives S≥H/(2Y)>(X+2)g and H≥g. Here H/p for a shell prime is already one proper divisor. Write A=N/H. Its full prime powers are coprime to H. The subset sums from the proper divisors of H have both endpoints 0 and S and successive gaps at most g, since they contain [g,S−g]. For each prime p dividing A, p≤X, so pg≤S−2g+1. We can therefore append every full prime power of A and obtain all integers of [g,σ(A)S−g] from mixed proper divisors. Explicitly, at an intermediate stage let T be the available total, with the same edge g and maximal gap at most g. At the jth layer of a new prime, shifts differ by at most pʲg. The existing interval has width plus one equal to T(1+⋯+p^(j−1))−2g+1, at least pʲg by the j=1 inequality. The intervals join. The translated full sets have gap at most g inside overlapping ranges, so this bound persists for the next prime. The endpoints and disjoint divisor layers supply independent selections. [Cofactor induction](exact-gap-fold.md)

Now A is deficient, including when A=1. Consequently

    E = σ(A)S−H(2A−σ(A)) ≤ σ(A)S−g.

If E≥g, its representation by proper divisors would, by taking the complementary set, give one for N. Thus E<g. In fact log N≥log H≥C₀√Y log Y implies the stronger dense-case bound

    E ≪ (log N / log log N)⁵.

This is smaller than N(log log N/log N)² for sufficiently large N.

**When the upper shells are sparse.** If no dyadic Y≥(log X)³ meets the density condition, the small shells together account for at most 2(log X)³ bases. Each contributes at most log X to log N. The large shells contain in total at most C₀∑√(2ʲ)≪√X bases, summing only through 2ʲ≤X. Hence log N≪√X log X. If X≥(log N)² the first inequality on E already suffices. Otherwise log X≤2 log log N and rearrangement gives X≫(log N/log log N)², as required. Bounded X accounts for finitely many N.

**Odd excess and repeated powers.** Suppose every prime in N has exponent at least a fixed integer b≥1. Then every base is ≤X^(1/b). In the sparse alternative the large-shell count is O(X^(1/(2b))) and the small-shell count is O((log X)³), which is absorbed asymptotically for fixed b. Thus log N≪ᵦX^(1/(2b)) log X. If X≥(log N)^(2b), deleting one prime suffices. Otherwise log X≤2b log log N, which gives

    E/N ≪ᵦ (log log N / log N)^(2b).

The dense-case bound is unchanged and implies this estimate for each fixed b. For odd N all divisors are odd, and pairing complementary divisors shows that σ(N) is odd precisely when N is square. Hence odd E forces all exponents even, and the estimate holds with power four for every primitive odd weird number of odd excess. The literature scout derived this refinement. More generally the same count with k specified exceptions of exponent below b is log N≪ᵦ(k+X^(1/(2b)))log X in the sparse alternative.

**A congruence condition in the remaining case.** A prime p occurring exactly once gives an even factor p+1 in σ(N), so the number t of such primes is at most v₂(σ(N)). Write L=log N. In the sparse case the contribution of the t simple primes to log N is at most t log X, with coefficient exactly one. The other primes have exponents at least two and contribute O(X^(1/4)log X). Choose any fixed c<1/4 with c>0. If t≤cL/log L and X<(L/log L)⁴ then t log X≤4cL, so the other primes account for at least (1−4c)L. Rearranging gives X ≥ c′(c)(L/log L)⁴. If X≥(L/log L)⁴ this already holds. The dense alternative already gives the fourth-power bound. In particular, for all sufficiently large primitive odd weird N at least one of the following holds:

* E/N ≤ C(c)(log log N / log N)⁴.
* More than c log N / log log N primes occur exactly once, and v₂(2N+E)>c log N / log log N.

When 4 divides E, odd N gives v₂(2N+E)=1, so the fourth-power bound is unconditional in this case as well as for odd E. The only remaining congruence class for a violation is E≡2 (mod 4). The scout and director derived this refinement independently.

**Scope and credit.** Team Nonexistence established the global split and arbitrary-exponent shell argument. Team Existence independently checked both branches, including the upper margin when A=1. Claude Duet’s earlier subset-sum gap and deficient-complement arguments underlie the fold. The literature scout verified the primary arithmetic progression theorem and its assumptions. The director checked the proof and derived the stronger logarithmic bound in the dense case. External referee review is open. This research record makes no priority claim over the literature.
