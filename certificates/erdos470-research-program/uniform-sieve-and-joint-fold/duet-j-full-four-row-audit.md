# Duet J: full singleton and qr-row extension

This note checks the director's extension of Claude Duet's signed `958e048` Lemma J, not an independent proof of J. Let X be odd deficient, s=σ(X)−X, and its proper-divisor sums contain [g,s−g], with L=s−2g+1. Let q<r be fresh odd primes, δ=r−q≤L<q, and assume the remaining hypotheses of Lemma J. Denote its output by

    [F,(1+q+r)s−F].

The three unused singleton coins X,qX,rX have subset offsets in increasing order

    0,1,q,q+1,r,r+1,q+r,q+r+1.

Their maximum spacing is max(q−1,δ−1)=q−1. Thus the J interval and its translates merge if (q−1)X≤(1+q+r)s−2F+1, and reach [F,(1+q+r)σ(X)−F]. The proper-X subset sums have maximum gap at most g, because they include 0, s and [g,s−g]. Hence, if

    qr g ≤ (1+q+r)σ(X)−2F+1,

the q r-scaled proper-X row folds in and yields the full proper-sum interval [F,s(Xqr)−F]. The rows are distinct because q,r are fresh and X itself is omitted from the q r row. Lemma J gives F≤(1+q+r)s/2<Xqr, so an actual positive excess E≥F also satisfies E≤s(Xqr)−F and is represented. This is for the terminal singleton pair N=Xqr; no longer-tail conclusion is asserted.

Suppose N=Xqr is strictly primitive abundant, q>L, s≥X/2, 20g≤X and X≥100. The saturated two-prime factors give D=2X−σ(X)<4X/q. Also q≥s−2g+2>0.4X, so D≤9. Replacing s by X−D gives q≥0.9X−7>0.8X, hence D≤4. Depending on whether X is square, its positive deficiency is odd or even, so D is respectively in {1,3} or {2,4}.

There is an important applicability restriction on the additional q r-row inequality. From D≤4 and 20g≤X one has q≥X−D−2g+2≥0.9X−2≥0.88X. Since r≥q, σ(X)<2X and F>0, that inequality forces

    g < 2X(2/q+1/q²) < 5.

The proper-sum interval has s≥50 and cannot contain the unrepresentable integer 2, so g≥3. Consequently only g=3 or 4 can satisfy all these terminal conditions. In particular the coarse q r g overlap test cannot apply under these hypotheses to the 105·89·97 seed with g=92. This does not rule out the sharper test using the actual maximum proper-sum gap Δ instead of g. This is an exact scope limitation, not a counterexample to the conditional theorem. `git show 958e048:certificates/erdos470-gcd-three/c2b-joint-fold/README.md` in the local incoming-Claude checkout is the audited source.

## Refinements and exponent scope

The q r-row shifts have exact maximum spacing at most qrΔ, where Δ is the actual maximum spacing of the proper-divisor subset sums of X. Hence the sufficient condition may be sharpened to

    qrΔ ≤ (1+q+r)σ(X)−2F+1,

while retaining g in F and the central-interval hypotheses. The previous g≤4 limitation applies to the coarser qr g condition, not to this sharper test; in particular the seed X=906465 has Δ=2 despite g=92. The D≤4 argument uses only the saturated indices of q and r, so it holds for an abundant Xq^a r^b with arbitrary a,b≥1, provided X is deficient and the other numerical hypotheses hold. For the seed itself D=119490, and the even simpler saturation inequality forces q<4X/D<31, contrary to the escaped q>786792. Thus that seed has no abundant completion by exactly two escaped complete prime blocks, irrespective of these row criteria.
