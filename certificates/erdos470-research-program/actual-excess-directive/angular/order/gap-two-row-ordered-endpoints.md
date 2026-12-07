# A wider two-prime region at every exterior height

Keep the hypotheses of [the all-height close-pair proof](gap-close-pair-all-heights.md). Thus N=Pq^a r^b is abundant, H|P for the fixed odd H, d=2P−σ(P) belongs to {6,18,30}, and the proper divisors of P represent [g,P−d−g] with g=954. The fresh exterior primes satisfy q<r and both N/q and N/r are deficient. Put S=σ(P), Δ=r−q and E=σ(N)−2N.

**If E≥954 and q+2Δ≤P−d−1907, then N is semiperfect for all positive a,b.** The width requirement for the permitted difference Δ at a fixed q improves by the factor 1951/2 over the previous inequality. The proof uses the actual divisors of the same P and actual E of the same N. Larger separations and E below 954 remain outside its scope.

## The small endpoint sums

Let C be the subset sums of the 22 divisors of H not exceeding 1951. A [literal finite check](check-gap-two-row-ordered-endpoints.py) gives two choices of attainable sums z, each with initial z=0 and upward increments at most 2.

* For t increasing from 0 to g−1, choose z∈C with t−z∈C. Append z(g)=0, which uses the start of the center.
* For h decreasing from g−1 to 0, choose z∈C with h+z∈C, starting from previous z=0 at h=g. Finish with z=0 at h=0. Thus at t=S−h use y=S−(h+z), obtained by complementing a full P-divisor subset. Then y+z=t.

The finite check greedily selects the largest allowed z at each next step and verifies all the stated memberships. Each chosen z is at most 309. A large **downward** jump causes no obstruction. If closed integer intervals have the same length W, and their starts increase by at most W at each step while decreases are arbitrary, their union contains the span between first start and last end when the last start is at least the first. For any integer in that span, its first interval end reaching it has start no larger than it. This follows from the previous end being strictly smaller and the bound on the upward jump.

## Coverage through the q-levels

Put M=P−d−g. Before using the pairs of rows at level j, let the attainable interval be [g,U] with length W and take m=q^(j−1). The newly available rows are mq times the divisors of P and mr times the divisors of P. Choosing P-part sums y,z adds m(qy+rz)=m(qt+Δz) when t=y+z. Rows at distinct levels have distinct exterior valuations. All these divisors are proper. In the first row r is absent, and the second omits at least one factor q. At level j=1 the old interval is the center [g,M]; thereafter its length is at least S q^(j−1). In either case W≥m(q+2Δ).

The low endpoint choices cover through the start of the first center band because consecutive upward jumps of their offsets are at most m(q+2Δ). Take the entire first center y∈[g,M] with z=0, and again with z=1951, both covered bands since consecutive starts differ by mq. The translated copy at z=1951 overlaps the first copy because q(M−g)≥1951r. Here q>P/15 and r<P, and it suffices that P>d+2g+15·1951, which holds from H|P. The translated copy also reaches the second center y∈[P+g,S−g] with z=0, because 1951r≥q(d+2g). The second center through t=S−g connects to the high endpoint itinerary and its last offset mqS. This proves coverage of [g,U+mqS] at each level. Induction gives

    [g,U_a],   U_a = S σ(q^a)−P−g,

with only r-exponents 0 and 1. In particular the first-level endpoint is U₁=qS+P−d−g.

## Reaching the actual excess

Since Pq is deficient and T=2P/d is an odd composite integer, q>T−1 gives q≥T+2>P/15. Abundance under exterior saturation gives q<2T≤2P/3. As q+2Δ≤P−d−1907, r<P and Δ<P/2. Every bound below uses only these facts and P≥H.

* If a=b=1, then δ=dq−S≥3d, and E=qS+S−δr<qS≤U₁.
* If a=1 and b≥2, add the unused proper divisor qr to the first interval. It satisfies P+g<q²<qr<qP≤U₁−g+1. Thus its translate fills through at least Sσ(q), while N/r deficient gives E<Sσ(q).
* If a≥2 and b≥2, reserve r², unused in all preceding rows. The inequalities P+g<q²<r²<P²<Sq²≤Uₐ−g+1 ensure complete coverage through Sσ(q^a). Again E<Sσ(q^a) by deficient N/r.
* If a≥2 and b=1, use only the first level and reserve q² times the fixed H-divisors 1,3,5,7,9,15,21,35,45,63,105. All are fresh proper divisors. Starting with interval length U₁−g+1≥2q², one can add every scaled coin with no gap because each unscaled coin is at most 2 plus the sum of its predecessors. Their sum is 309. The endpoint after adding them exceeds S(r+1), because 309q²>(309/225)P²>P²+P+g>SΔ+P+g. Deficiency of N/q gives E<S(r+1).

The deletion inequalities in these cases are applications of E(N)=r E(N/r)+σ(Pq^a) or its symmetric version. In each case E≥g is represented. Taking the complementary proper divisors proves semiperfection.

## Where a remaining pair can lie

For a hypothetical weird N in the same prefix setting with E≥954, the widening theorem forces 2r−q>P−d−1907. Saturation gives (q−T)r<T(q−1) with T=2P/d and q>T. On writing u=q/T, these combine to

    (u−1)(d/2+u−(d+1907)/T) < 2(u−1/T).

Since (d+1907)/T<1/1000 for the fixed H, one necessarily has

    d=6:   q/T<7/4,
    d=18:  q/T<5/4,
    d=30:  q/T<8/7.

Indeed (u−1)(d/2+u−1/1000)−2u is strictly increasing for u≥1 at each of these d, and is already positive at the corresponding listed bound. This narrows the first remaining prime toward the abundance threshold without placing any exponent bound.

Director derivation from the previously documented two-supplier rows and all-height extension, with exact arithmetic endpoint checks. Nonexistence II independently examined the one-sided interval argument and the use of spare divisor rows. An external referee verdict remains open.
