# All exterior exponents in the close-prime region

This continues the [three-row interval](gap-six-close-pair.md) for the [fixed deficient core H](physical-core-all-heights.md). Let N=Pq^a r^b be abundant, with H|P, P odd, q<r distinct fresh odd primes and a,b≥1. Suppose d=2P−σ(P) is 6, 18 or 30, and the proper divisors of P attain the center [g,P−d−g] with g=954. Assume that N/q and N/r are deficient. These are necessary hypotheses for the contemplated divisibility-minimal weird multiple of H. Write S=σ(P), Δ=r−q and suppose

    q+1951Δ ≤ P−d−1907.

Then if its actual excess E=σ(N)−2N is at least 954, N is semiperfect at **all** positive a,b. In particular, a divisibility-minimal weird multiple of H in this branch must violate the close-prime inequality or have smaller actual excess. This statement neither asserts a physical prefix P of the specified deficiency exists nor treats larger separations.

## Exact sums at every q-height

The previous theorem constructs the interval [g,U₁] where U₁=qS+P−d−g, using exterior valuations (0,0), (1,0), (0,1) only. In its proof, every integer t∈[0,S] can be written t=y+z, with y and z subset sums of the full P-divisors, z≤1951, and z=0 at the endpoints.

For each j=2,…,a, use two new rows with exterior factors qʲ and qʲ⁻¹r. In the first choose the divisors whose P-part sums to y, in the second those whose P-part sums to z. This adds

    qʲy + qʲ⁻¹rz = qʲt + qʲ⁻¹Δz.

The two new rows and all earlier rows have distinct exterior valuation pairs. Every coin in either row is proper in N. The qʲ row omits r, and the qʲ⁻¹r row omits at least one factor q. Suppose the earlier rows cover [g,Uⱼ₋₁] with

    Uⱼ₋₁ = P−d−g + S Σᵢ₌₁ʲ⁻¹ qⁱ.

There are Uⱼ₋₁−g+1 ≥ S qʲ⁻¹ integers in this interval, because P−d−2g+1>0. The absolute difference between the starts of consecutive translated intervals is at most (q+1951Δ)qʲ⁻¹ ≤ S qʲ⁻¹. Therefore the intervals have no integer gaps, and their translations for t=0 and S give coverage of [g,Uⱼ], where Uⱼ=Uⱼ₋₁+Sqʲ. This proves coverage of

    [g,Uₐ],   Uₐ = S σ(q^a)−P−g,

using only r-exponents 0 and 1. The full row upper total need not equal Uₐ.

## The actual excess and one reserved divisor

Set T=2P/d. For the three d, T is P/3, P/9 or P/15, all odd composite integers since H|P. The deficiency of Pq, which divides N/r, implies q>T−1. Hence q≥T+2 and q>P/15. Since N is abundant, saturation gives (1−1/q)(1−1/r)<1−1/T. The left side is at least 1−2/q, so q<2T≤2P/3. The close-prime condition gives Δ<P/1951. Thus

    r² < (1+15/1951)² (2/3)Pq < Pq ≤ U₁−g+1
    q² > P²/225 > 2P²/1951 + P+g > SΔ+P+g.

The last polynomial inequality already holds at an integer P=10,000 and increases relative to P+g thereafter, and the fixed H exceeds 10,000. The [short replay](check-gap-close-pair-all-heights.py) checks the rational coefficients and endpoint constants.

If b≥2, the divisor r² is proper and has a fresh exterior valuation. Its translates of [g,Uₐ] join that interval and cover through Uₐ+r²≥Sσ(q^a). The deficiency of N/r and the exact incremental identity

    E(N)=r E(N/r)+σ(Pq^a)

give E(N)<Sσ(q^a). Thus the actual E≥g is attained.

If b=1 and a≥2, use only the initial interval and reserve q²; do not use the later qʲ rows. Its translated interval joins the original because q²≤r²≤U₁−g+1, and

    U₁+q² > U₁ + SΔ+P+g = S(r+1).

Deficiency of N/q now implies E(N)<σ(Pr)=S(r+1), using the same identity with q removed. The a=b=1 case uses the earlier proof, or directly δ=dq−S≥3d and E=qS+S−δr<qS. All representations concern E of the same physical N. By complementing the selected divisors, their existence proves semiperfection.

Director derivation, using Terra Nonexistence II's earlier disjoint-row analysis and audit of the starting interval. Terra Nonexistence II independently reviewed the extension, the reserved divisors and the bounds on the actual excess. The prime bounds here follow directly from deficiency of Pq and saturation. An external referee review remains open.
