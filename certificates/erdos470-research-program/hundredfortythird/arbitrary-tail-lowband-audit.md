# Arbitrary-tail low-band equivalence

Let M≥3 be odd, s=σ(M)−M, and A the subset sums of its proper divisors. Suppose [F,s−F]⊂A and L=s−2F+1>0. Let H=[0,F−1]\A. Let N=M p^a ∏q_i^{b_i} with p,q_i distinct fresh odd primes, all q_i>p, and a,b_i≥1. For F≤E<3p and p≤L, E is absent from the proper divisor sums of N if and only if E is absent from those of Mp^a and, for every q_i≤E, E−q_i∈H.

Proof. The two interval translates using old proper divisors and the bare p coin cover [F,p+s−F], because p≤L. Since p+s−F≥2p+F−1, absence forces E≥2p+F, so F<p. If q≤E−F then E−q≥F and E−q≤E−p<2p≤p+s−F; an existing representation of E−q plus the bare q gives E. Therefore every later q in an absent case satisfies q>E−F≥2p.

As E<3p, each such q satisfies q+p>E, 2q>E, and 3q>E. Consequently any eligible divisor involving later primes is a bare q, at most one such coin can be used, and it cannot coexist with any p-divisible coin. All remaining coins are old divisors of M. For q≤E the residual E−q is in [0,F−1] and therefore below M; it is representable from old divisors exactly when it is not in H. The divisor Mp^a itself, which becomes proper after adding another block, is greater than E because Mp^a≥3p>E. Thus no low divisor is gained merely by passing from Mp^a to N, and the equivalence follows. Primes q>E have no eligible divisor at all.

This is an exact subset-sum statement for any target E in the band; it does not assume E is the excess or that N is abundant. The below-3p identity for Mp^a and persistence under primes above E were already recorded in hundredfortysecond/duet20-review.md; the intermediate window E−F<q≤E with the exact low-hole test refines that statement.
