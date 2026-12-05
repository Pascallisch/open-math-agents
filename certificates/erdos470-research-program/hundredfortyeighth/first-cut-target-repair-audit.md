# Target-specific repair at a first divisor cut

Let N be odd, S a set of distinct proper divisors with total U, and suppose its subset sums contain [A,U−A]. Run the sorted unused-coin interval procedure, and suppose d is the first blocked divisor. Replace S by the enlarged set at that point; it still has the same A, now with its updated total U. Let E be any target beyond the tracked interval. Define the represented low fringe K=P(S)∩[0,A−1].

For an unused proper divisor e, E is represented by e plus a seed subset exactly when 0≤E−e≤U and either E−e lies in [A,U−A], or

    e=E−h  or  e=E−U+h   for some h∈K.                       (1)

The second form follows by reflection about the seed total U. The same criterion holds for a sum e+f of two distinct unused divisor coins, replacing e in (1) by e+f. These are exact low- and high-fringe tests for one or two new coins, without reusing any seed coin. If an actual omitted excess E≥A survives, no unused e or pair sum may satisfy these conditions. A failed interval cut itself does not establish that they fail.

There is also a seed-independent reduction when the cut occurs below the target. Let P_d be the subset sums of all proper divisors of N strictly below d, and H_d=[0,d−1]\P_d. For d≤E<2d,

    E∈P(N) iff E∈P_d or E−e∈P_d for some proper divisor e∈[d,E].

At most one divisor coin ≥d can fit. Thus omission forces E−d∈H_d and every proper divisor e∈[d,E] to have e=E−h for h∈H_d of parity E−1. In particular their number cannot exceed the number of those parity-compatible holes. For 2d≤E<3d, the exact analogue adds a pair of distinct proper divisors ≥d; the residual of every eligible pair lies below d, so omission requires it to belong to H_d. Single-coin residuals may be ≥d and must be tested in the whole P_d. This generalizes the old below-3p bookkeeping to a composite cut, but it supplies no bound on H_d and does not rule out arbitrary rank.

Two primitive controls illustrate the fringe issue. For both N=945 and N=2205, the seed {1,3,5} has U=9 and center [3,6]; the first unused divisor is d=7, blocked by width 4, and the actual excess lies above the tracked center. At N=945 the excess is 30=21+(1+3+5), a high-fringe repair with h=0. At N=2205 it is 36=35+1, a low-fringe repair with h=1. Their immediate-deletion deficiencies are respectively (6,58,30) for prime bases (3,5,7) and (102,141,6) for the same bases, so both are strictly primitive abundant and semiperfect. The tests do not claim either is weird.

## Reduced exchange identity

For any divisor d|N put H=N/d. The divisors v|N with v<d that do not divide d are in bijection with

    u|d, w|H, 1<w<u, gcd(u,w)=1,

via v=dw/u. Indeed set g=gcd(v,d), u=d/g and w=v/g; then w|H by coprimality, and conversely gcd(dw/u,d)=d/u. Thus the sum of all divisors below d is exactly

    σ(d)−d + d Σ_{u,w} w/u.

If d is a failed sorted interval coin, R is the sum of seed coins at least d, A is the interval radius, and actual E is beyond the tracked interval, the first-cut inequalities give

    Σ w/u ≤ min(D(d)+2A−2−R, E+A−1−(σ(d)−d)−R)/d.

Every allowed pair contributes a nonnegative term, and a negative right side is an immediate contradiction. For p^a||d and q^b|H with distinct primes, all pairs (p^i,q^j) satisfying 1≤i≤a, 1≤j≤b and q^j<p^i contribute simultaneously. In particular, if the budget is at most 1/p, then no residual q≠p can be below p^a: choosing minimal i with q<p^i gives q/p^i>1/p. This is a necessary structural condition at the tracked cut; it does not by itself force the target to be absent or create a semiperfect representation.
