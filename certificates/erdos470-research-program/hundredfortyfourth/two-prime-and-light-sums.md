# Exact two-coin late tail and restricted light-prime obstruction

Director, independently checked by Team Nonexistence. All statements use actual divisor coins of an odd unitary completion `N=CB`, C≥3, B>1. Let `Y` be the complete full divisor subset sums of C, containing `[F,U]` for integers `0≤F≤U`. Let `W=U−F+1` and `H_F={0≤h<F:h∉Y}`. The first fresh prime is q₀.

## One more regime after a greedy stop

Suppose `q₀>W` and `n≤3W+2` for a nonnegative target n (if n≤U in the interval it is already covered). Then `n<3q₀`. All divisor coins of N up to n are old divisors of C or bare fresh primes, and at most two fresh coins fit in any representation. All relevant coins are proper, because `N≥Cq₀≥3q₀>n`. Thus the exact old targets to check are `n`, `n−q` and `n−q−r` for distinct fresh primes, ignoring negatives. This extends past the [one-coin stopping threshold](../hundredfortythird/late-tail-interval.md) whenever the earlier threshold is smaller.

If a target survives, individual fresh primes must avoid `[n−U,n−F]`. Any pair of distinct fresh primes has `q+r≥2q₀+2≥2W+4>n−U`, since `U≥W−1`. So if the two least fresh primes have sum ≤n−F, the target is represented. Otherwise every eligible pair up to n must leave exactly an old low hole `h∈H_F`, i.e. its sum must be in `n−H_F`. This includes pairs incorporating a prime near n minus another coin; no pair using an exponent layer is assumed available.

When `q₀<n−U`, all other fresh primes below `n−U` are forced into the open interval `(n−F−q₀,n−U)`, which has `q₀−W` integer slots before discarding evens, previously used bases and nonprimes. Higher fresh primes up to n must each equal `n−h` for `h∈H_F`. Consequently at most `1+ceil((q₀−W)/2)+|H_F|` fresh bases up to n can occur in this branch, or at most `|H_F|` if q₀≥n−U. No bound on the number of fresh primes above n follows.

## A restricted-sum bound with no three-prime target ceiling

Fix k≥1 and assume `k q₀≥n−U`. Let `q₁<…<q_m` be the fresh primes up to `n/k` (the light primes). If m≥k, every selection of k distinct light primes leaves an old remainder in `[0,U]`. For n to be missing, every remainder must be in `H_F`. Each remainder has parity `n−k`, and is at least

    h_min = n − sum of the k largest light primes
          ≥ n − k q_m + k(k−1) ≥ k(k−1).

Odd distinct prime spacing gives the middle inequality. The restricted k-sum set has at least `k(m−k)+1` distinct members: the monotone chain moves from the first k indices to the last k indices by increasing one coordinate at a time. Thus `k(m−k)+1` is at most the number of old holes in the required parity and at or above `h_min`. In particular if `F≤k(k−1)`, fewer than k light primes can occur in a completion omitting n. This argument provides a necessary condition; for large n other divisor coins may still represent the target. It needs no bound on n relative to 3q₀, no exponent bound, and no restriction on the remaining (heavy) primes. For k=2 it gives `m≤floor((|eligible holes|+3)/2)` when m≥2, not just a bound on the neighbors of one prime.

At an exact positive excess these restrictions apply to a weird candidate. For example if the unitary core gcd `d=gcd(C,σ(C))` has no multiples among the surviving parity-filtered H_F, distinct light primes in a two-coin surviving tail cannot occupy opposite residues modulo d: their admissible pair leaves a multiple of d. This uses a necessary residue restriction and does not bound late abundance by itself.

## Concrete controls

C=315 has old proper interval `[3,306]`, width 304. Target 630 exceeds `2U−F+1=610`, is omitted by the old full sums, and neither fresh prime 313 nor 317 repairs it alone at any exponent: the respective old remainders 317 and 313 are absent for different old-row reasons. The pair repairs it as `630=313+317`. The core gcd 3 allows the target, but this is not an abundance equality. Other distinct two-prime controls and their precise restrictions were found by Team Existence.

For comparison, C=315 with fresh singleton tail `313,631,641,643,647,653` is actually abundant but still misses 630, because every fresh base except 313 is greater than it. Its **actual** excess is `30167466322447062`, not 630. An exact explicit 22-divisor sum at that excess certifies the number semiperfect. This is a real control against treating omission of an arbitrary gcd-compatible target as evidence of weirdness.

The sharp small light-sum control from Team Nonexistence is `C=3,[3,4],n=14,q=(5,7),k=2`: equality `kq₀=n−U` is allowed, the only pair leaves the old hole 2, and n is indeed absent in 105. This is not an exact positive excess.
