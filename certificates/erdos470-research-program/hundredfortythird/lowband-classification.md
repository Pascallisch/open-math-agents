# Exact first-band classification and arbitrary later fresh tails

Director and Team Nonexistence, integrating Claude Duet's [signed sufficient criterion](../hundredfortysecond/duet20-review.md). There is no rank or exponent restriction on the tails below. The restriction is on the target's position and the width of an actual old central interval.

Let M≥3 be odd and deficient. Set `s=σ(M)−M`, `g=M−s>0`, `S=M+s`. Let `A` be all proper-divisor subset sums of M and `Y=A∪(M+A)` all its divisor subset sums. Its low holes are `H={h≤s/2:h∉A}`. Put `F=1+max H` and `L=s−2F+1`; if H is empty, use F=0. Assume a fresh odd prime `p≤L`. The nonvacuous setting has H nonempty (if A has no holes, 2∉A forces s=1 and L=2). By reflection about s, `[F,s−F]` is contained in A. For every a≥1 and target `0≤n<3p`, the proper sums of `Mp^a` at n coincide with membership of `n` in `V=Y∪(p+Y)`: all available coins are old divisors or the singleton p. The set V is symmetric about `(S+p)/2`.

## Converse below 3p

For `F≤n<3p`, put `w=min(n,S+p−n)`. Then n is a hole **if and only if** either

1. `s+p<w<M`, an overlap of the two open central gaps; or
2. `w=p+s−h` for some `h∈H` with `0<p−h<g` or `p−h−g∈H` (Duet's original target after orientation).

The requirement `2p>s−h` in (2) is automatic from `w≤n<3p`. The problem of existence of an overlapping-gap hole is exact: for this prime it occurs precisely when `s+1<2p` and `p≤g−2`. In particular `g≤floor((s+1)/2)+2` is enough to suppress the entire extra case. This includes all deficient M of index at least 5/3. No separation between holes is needed for the proof. This is a converse for **the low band**, not for all center holes as a function of a capped p.

**Proof.** Because `2p≤2L<S−F`, a reflected w below F would force n≥3p, so `F≤w<3p`. Also `w≤(S+p)/2` implies `w−p<M`. If `w<p`, then w lies in `[F,s−F]`. If `w−p∈H`, then `w≤p+F−1≤s−F` and it is represented. A missing `w−p` below M is therefore the high hole `s−h` or is in `(s,M)`.

If `w−p∈(s,M)`, write it as `s+d` with d>0. Midpoint orientation gives `2d+p≤g`, hence `s+p<w=s+p+d<M`. Conversely each oriented w in this overlap misses both Y and `p+Y`. Its first possible integer `s+p+1` is below 3p and obeys the midpoint if and only if the two stated inequalities hold.

If `w−p=s−h` and w is itself an old high hole `s−h′`, then `p=h−h′` and `p≤L≤s−2(h′+p)−1`, giving `3p≤s−2h′−1<w`, a contradiction. w cannot be an old low hole because `w≥F`; it cannot be in or beyond the shifted high holes because `w−M=p−h−g<p≤L`. Thus w can be missing only in `(s,M)` or `M+H`, precisely (2). The converses follow by reading the respective two omissions backwards and using the reflection of V. In particular every missing target in this band belongs to `(s,M)∪(M+H)`: the reflection of a gap overlap is again a gap overlap, and the reflection of a Duet target is `M+h`.

## Adding any number of fresh primes and powers

Let p be the least fresh prime in an odd N made by adding a nonempty fresh prime-power tail to M. With `p≤L` and `F≤n<3p`, the following is an **exact** criterion for n to stay unrepresented in the proper divisors of N:

- n is a hole of `Mp` according to the oriented test above; and
- every other fresh tail prime `q≤n` is of the form `n−h` for `h∈H`.

Here all tail primes greater than n are irrelevant and all exponents may be arbitrary. To prove this, the centered old interval and its translate by p already cover `[F,p+s−F]`. If n is still missing then `n≥p+s−F+1≥2p+F`, so F<p. Any other prime `q≤n−F` would give `F≤n−q≤p+s−F` and complete a representation with a new singleton q. Otherwise all later q exceed `n−F≥2p`, so no pair containing q can fit the target, even with the least coin p from the fresh primes. Every such q≤n must be used alone from the fresh primes, and leaves a nonnegative old remainder below F. There are no nonsingleton tail divisor coins below 3p. Thus when n is missing in the first pivot, a later low q repairs it exactly when the available old remainder is not a hole. This proves the criterion in both directions. In particular the second fresh prime in a surviving candidate must exceed `n−F≥p+L`, and any later prime up to n belongs to a finite explicit set, not just an interval of compatible primes.

At the exact excess `n=E(N)>0`, a represented target certifies semiperfection by complement. If M is the unitary core, put `d=gcd(M,σ(M))`; n must be divisible by d. The two reflection partners sum to S+p≡p mod d, so when d>1 at most one of each pair can be the actual excess. For a direct Duet target its residue test is `p≡h mod d`; for the reflection it is `d|h`. Any admissible later q≤n leaves h∈H, with gcd(h,d)=1 because q is fresh and n≡0 mod d. Also q>2p and q<n<3p, so q∤n and the exact excess equation forces q∤σ(N), including the old and pivot sigma factors. These restrictions neither assert the actual abundance equality nor cover the region below F, at least 3p, or with first p above L.

The gcd also makes the possible exact low-band targets a core-only finite list: the `g/d−1` multiples of d strictly between s and M, and `M+h` with `h∈H` divisible by d. This is a necessary list, not sufficiency. If g=d and no old low hole is a multiple of d, semiperfection follows throughout this target band.

The gap-overlap exception is real: `M=1925`, `p=541` gives `s=1051`, so both 1593 and 1594 lie in `(s+p,M)` below 3p. The integer replay reproduced the complete classification across 29,809 eligible pivot pairs for odd deficient M<6000 with no separation assumption, including 56 gap overlaps. It also reconstructs full truncated divisor coins under 137 actual small-tail supports at two exponent assignments. The proof, independently audited by Team Nonexistence, supplies the unrestricted statement; the numerical controls are not witnesses.
