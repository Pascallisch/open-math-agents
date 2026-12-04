# A finite window for every prime at the smallest remaining rank

Let V=3003², S=σ(V)−V=9,017,190, and K₀=S−13. Every odd weird multiple of V has **at least 410 different prime factors beyond 6,011,728**, including **at least 409 beyond 9,017,177**. Hence it has at least 414 distinct prime factors and at least 2,859 decimal digits. If it has exactly 414 distinct prime factors, then **its largest prime divisor is at most 79,216,035**. Exponents and excess are unrestricted throughout.

Use Team Nonexistence's [two-prime proof](core-pair-repair.md). In a minimal weird divisor containing V, its final unprocessed tail after a deficient prefix W has at most one prime at most K=σ(W)−W−13. It has at least 409 distinct primes greater than K. Each tail prime exceeds (σ(W)−13)/3≥(σ(V)−13)/3>6,011,728. If no smaller prime remains, the number n of tail primes satisfies n>dK/(2W)≥819K₀/(2V)>409 by the reciprocal sum bound, for d=2W−σ(W). If a smaller prime remains, it is additional to the 409 above K. Thus in either case at least 410 distinct tail primes are necessary. These prime restrictions pass to every original weird multiple.

If the original weird multiple has only 410 fresh primes, its chosen minimal weird divisor has all 410 in the terminal tail. The prefix is necessarily W=V. For the largest prime P, relax the other 409 primes to their smallest possible distinct values respecting the thresholds. The smallest prime greater than 6,011,728 is a=6,011,741. Let p₁,...,p₄₀₈ be the first 408 primes greater than K₀, ending at 9,023,489. If all primes exceed K₀, replacing the smallest by a only increases the index upper bound. Core exponents equal two. Therefore abundance and the infinite geometric bounds require

    1 < U·P/(P−1),    U = σ(V)/(2V) · a/(a−1) · ∏ pᵢ/(pᵢ−1).

Exact rational arithmetic gives U<1 and 79,216,035.231 < 1/(1−U) < 79,216,035.232. Hence P<1/(1−U) implies the claimed cutoff. For the digit count one may take V times a and the first 409 primes above K₀. Integer multiplication gives 2,859 digits. These constraints cover only multiples of V. No weird number at this rank is known to us.

The director derived the extremal-rank argument from Team Nonexistence's repair and Team Existence's core. [Exact arithmetic and layer controls](check_fold.py)
