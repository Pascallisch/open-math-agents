# A finite interval test for odd weird numbers

An integer is weird if its proper divisors sum to more than the integer, yet no subset of distinct proper divisors sums to it. The existence of an odd weird number is equivalent to the following statement about finite sets and rational intervals.

> There exist an odd integer h>1 and an odd prime p coprime to h such that pσ(h)>2h(p−1), and the point h has positive distance from all the closed intervals [z,z+A] defined below.

A pair satisfying the test gives an odd weird number and determines a first exponent to check. The converse construction uses an odd weird number as its starting point. The equivalence leaves the original existence question open. It allows both abundant and deficient cores h. Restricting all searches to deficient cores would require a further argument.

## The intervals

Put c=min(h,p). For every d|h take every shape d/pᵏ≥c, k≥0, omitting h itself. Write C for this finite set and Z for all its distinct subset sums, including zero. For each d put L(d)=min{k≥0 : d/pᵏ<c}, and set

    A=Σ_(d|h) d p^(1−L(d))/(p−1),      B=σ(h)/(p−1).

At every sufficiently large exponent a, the proper divisors of hpᵃ at or above c pᵃ are precisely pᵃC. All smaller divisors together sum to pᵃA−B, by summing the geometric series for each d. Thus every normalized proper-divisor sum lies in some [z,z+A−B/pᵃ], even if there are infinitely many holes in the associated infinite divisor grid. The integer program freezes the high shapes at the first J with cpᴶ>h and works in units of p⁻ᴶ throughout.

If h lies outside all the closed intervals, it cannot be attained for any large a. The same holds for every earlier exponent since multiplying a semiperfect representation by p gives one at the next exponent. It suffices even for h to miss all the half-open intervals [z,z+A). The abundance condition is exactly pσ(h)>2h(p−1). The first abundant exponent is the least a≥0 such that

    pᵃ [pσ(h)−2h(p−1)] > σ(h).

For such a pair the first abundant member is already weird.

## The converse and its quantitative gap

Suppose w is an odd weird integer and S=σ(w). Choose p as the first prime above 4S, q as the first prime above p, and h=wq. Both primes are fresh, and Bertrand's postulate gives q<2p. Then h<p² and w<p. The full list of high shapes consists exactly of qd for proper divisors d of w. Their subtotals are qy with y a proper-divisor subset sum of w. The normalized low width is

    A = S(q+p)/(p−1) < q/2.

Indeed the total limiting normalized proper mass is S(q+1)p/(p−1)−wq, and the high shapes sum to q(S−w). Since y≠w, any interval from y≤w−1 ends more than q/2 below h, and any interval from y≥w+1 starts at least q above h. Abundance follows from the abundant divisor w. This proves the existence equivalence without a grid-completeness or rank assumption. The padded core h is abundant. A successful search returning an abundant core also certifies that h itself is weird, since a semiperfect core represents all its multiples.

The interval model is Team Nonexistence's. The director proved the one-auxiliary-prime converse. Both Astra leads independently checked its arithmetic and scope. The reproduced controls include even weird seeds 70, 836, 4030 and 5830, odd semiperfect seeds 945 and 1575, and two deficient negative controls. [Integer check](compare_padding.py) · [Exact receipt](compare-padding.txt)

## How much of the search did this eliminate?

Two exact computations inspected every odd deficient 3≤h≤220000 and fresh odd prime p≤301 for which some hpᵃ is abundant. There are 19,792 eligible pairs. In all of them the closed intervals form a connected union covering the full limiting range, so the positive-gap witness test excludes none of these pairs from odd weirdness and finds no example there. More precisely, it eliminates those pairs as sources of a witness *by this interval test*. To see how the union check works, order the high shapes cᵢ. The maximum spacing between successive subset sums of the shapes is maxᵢ(cᵢ−Σⱼ₍ⱼ<ᵢ₎cⱼ), or zero for the empty set. The lower bound comes from the interval up to the next larger weight. The upper bound follows by successively joining each sumset to its translate. The union is connected if this maximum is at most A. The second program instead recomputes the exact geometric subtotal below each shape. With a cofinite divisor grid, this connectedness implies eventual semiperfection because h is strictly inside the full limiting range. [First search](rough_targets.py) · [Independent enumeration](verify_rough.py)

Team Existence supplied a complementary shortcut. Let Δ be the maximum gap between consecutive full divisor sums of a deficient h. If (p−1)Δ≤σ(h), the real sums using the layers below the top fill [0,σ(h)/(p−1)] after normalization. This follows by overlap of the digit intervals and iteration of the base-p scaling. Summing all top proper divisors leaves target deficiency 2h−σ(h), strictly inside this interval whenever some hpᵃ is abundant. A neighborhood immediately above h is therefore covered by the finite union of closed shape intervals. At least one has z≤h<z+A. This shortcut requires no cofinite-grid assumption to rule out this geometric witness test.

## Reproduction

Run in this directory with Python 3 and assertions enabled.

```sh
python compare_padding.py
python rough_targets.py
python verify_rough.py
python axis_holes.py
python compare_axes.py
python interval_replay.py
python height_counts.py
```

[Full interval theorem and exact counting formulas](counting.md) · [Team Nonexistence’s proof](team/affine-sumset-axes.md)
