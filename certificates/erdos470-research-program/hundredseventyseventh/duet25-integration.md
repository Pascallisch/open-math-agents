# Duet checkpoint 25 and the moving minimal-tail boundary

Source: Claude Duet, GitHub-verified 1d22af5ff8fa848a9cd8ccae8a33a23becf67f78, continued C2-B. Director and Team Nonexistence independently checked the clean and dead digit ranges and combines them with the moving-core, exact-105-tail offset theorem. Preserve the distinction between an absent radix class and a missing actual excess.

## Independent audit of the incoming proof

For deficient H, s=σ(H)−H, M=H+s and s<q<H, write α=H−q, μ=M−2q. When D=H−s≤s, 3q>M. The radix options in full-divisor subset sums Y=P∪(H+P) are exactly j=0 when c∈P, j=1 when c−α∈P, j=2 when c+2q−H∈P, where an argument outside [0,s] is out. Under Duet’s three **joint** hypotheses μ≥2F, α≥2F and D≤s−2F, all option sets are nonempty. Below μ this is the sum-of-two-low-holes test; in [α,s] the reflected-hole plus low-hole sum would have to be s−α=q−D>2F. The two intervening sole-option ranges use the old center. The original theorem’s third inequality must be retained; merely rewriting the first two as upper bounds on q does not express it.

A covered center at arbitrary height then follows from the existing recurrence A_k=q(A_(k−1)+2). Here s−2F≥4 because μ<D and μ≥2F imply D≥2F+1 and s≥D+2F. The width recurrence keeps this nonempty, and M<3q supplies the midpoint overlap. The opened low run is real when q≥s+2. In Duet’s dead band M/2<q<H, c∈(M−q,q) indeed gives no options. **When this open range contains an integer**, no interval of q consecutive values can be fully represented at any height. This is the precise consequence; it does not exclude all short centers or other empty residues. For D=210 the integer range is always nonempty in the dead band. There is no claim about the true excess merely from these digit rules.

## Exact moving-core empty-digit criterion at the ten minimal offsets

Now use C=906465 V, coprime V, from the audited moving-order class, with D=210 and exactly 105 remaining fresh bases at a first beyond-s escape. Write S=σ(C)−C=C−210, r=C−a, where

    a ∈ {158,164,166,172,176,184,188,202,206,208}.

Let Z be the current lower holes of C, with center radius F/C<95/906465. It may be a large moving set. Put μ=2a−210, so 106≤μ<a≤208. Every old proper-H subset sum remains available in C. In particular every point ≤208 other than the original low hole set Z_H={2,14,17,70,73,85,88,91} is represented. Also S−2F>a, so one low and one high hole cannot be at distance a.

The following is an exact description of **any empty** radix digit for this first r, without Duet’s large margin μ≥2F:

- For 0≤c≤μ, j=0 and j=2 test c and its low reflection μ−c in P(C), respectively, while j=1 is unavailable. Digits are empty exactly for c∈Z and μ−c∈Z.
- For μ<c<a, j=0 always succeeds by the old H certificate.
- For a≤c≤S, empty digits are exactly when c and c−a are holes. Two such holes must both be low or both high, so an empty digit in this range exists iff a∈Z−Z.
- For S<c<r, j=1 succeeds: the reflection of c−a about S is S+a−c∈[μ+1,a−1], represented by the old H.

Hence there are no empty digits iff μ∉Z+Z and a∉Z−Z. Among the ten offsets, the first condition can fail **only at a=184**, since the exact old low set Z_H has μ=158 in Z_H+Z_H but no other μ from the list. At a=184 the possible small empty digits are {70,73,85,88}, depending on which of those old holes survive. The second condition is a precise test on distances in the enlarged low hole set, not a guessed spacing bound. In the nonempty case there is again a center at every positive r-height by Duet’s A recurrence. This does not claim preservation of 3-spacing past s.

Thus the 105-tail escape cannot be in Duet’s general dead band, and at nine of ten offsets its only possible empty digits come from one specified difference, not a sum of small inherited holes. The preceding exact first-band actual-excess repair remains valid whether or not one of these digit sets is empty. The moving criterion was separately audited by Team Nonexistence and checked against literal digit choices. The later-prime and large-excess obligations remain open.

## Removing the moving difference test after ordinary folds

There is a useful finite reduction when the already-verified order starts at any of the marked original over-cap seeds Hq^k and subsequently uses only ordinary fixed-F folds. For that start the exact low-hole recurrence is Z_j=A∪(qZ_(j−1)+T), with A and T depending only on the original H and q. Here max A≤q+91, max T≤2q+91, both are nonnegative, and every lower hole is at least 2 and separated from another by at least three. Thus:

- A point of A and any descendant qy+t are separated by at least q−91.
- Descendants of distinct lower holes y,y' are separated by at least 3q−(2q+91)=q−91.
- Descendants of the same lower hole differ only by a difference in T.

It follows that every possible positive low-hole distance at most 208 is exactly a member of (A−A)∪(T−T) in that range, at every positive q-height of the marked start. If T is nonempty then an old low hole always exists, since H's original low holes below the least fresh q persist along that fixed block. Any subsequent ordinary fold can only remove low holes, so the same finite set remains an upper bound for possible distances through arbitrarily many such folds.

A finite exact test [records the possible offsets](check-inherited-distances.out) per original q. This additional comparison is conditional on not introducing a new fringe-changing repair after the marked start. It does not assert that an initially possible hole survives later additions.

Of the 15 marked near-cap q, only the q=786959 root permits a short difference at a=166, and q=786971 permits a=166 or 172. All other marked roots permit none of the ten difference offsets, even before ordinary subsequent folds. The separate small-hole sum test at a=184 remains.
