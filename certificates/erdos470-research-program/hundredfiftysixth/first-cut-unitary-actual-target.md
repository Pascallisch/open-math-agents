# Actual excess near a unitary first cut

Let N be an odd nonsquare with positive excess E, and let d be a proper deficient unitary divisor of N. Put g=gcd(d,σ(d)) and m=d/g. If d≤E<2d and E is omitted by the proper-divisor sums of N, then

    t=(E−d)/g

is an odd integer 1≤t<m that is absent from the proper-divisor subset sums of m. Consequently E≥d+3g; if 3|m then in fact E≥d+5g. This applies in particular if d is the first failed divisor cut, but does not require a seed or a rank bound.

Proof. Unitarity gives σ(d)|σ(N), while d|N; hence g|E. Deficiency and d>1 imply σ(d) lies strictly between d and 2d, so g<d and m>1. Odd nonsquare N has even σ(N), so E is even. Since d,g are odd, E−d and t are odd; d≤E<2d gives 1≤t<m. If t is a sum of distinct proper divisors u of m, the coins gu are distinct proper divisors of d and hence of N, and are all strictly smaller than d. Together with the distinct proper divisor d they sum to E. Thus an omitted E forces t to be a gap. Since 1 is a proper divisor of m, t cannot be 1. If 3|m, then t=3 is either outside the range t<m or itself a proper divisor of m, yielding the stronger bound.

The condition that d is unitary is essential for the stated reason g|E; for a nonunitary divisor σ(d) need not divide σ(N). The lower and upper target bounds and nonsquare parity are also explicit, and this is not a general odd-weird exclusion. An actual strictly primitive abundant control is N=945, d=27: g=1, E=30=d+3 and m=27, so E=27+3 is represented. Its immediate-deletion deficiencies at the bases 3,5,7 are 6,58,30. The control demonstrates the lower edge handled by the 3|m refinement; it is semiperfect, not weird.

## Portable normalization and an exchange repair

Unitarity and deficiency are not needed once g|gcd(d,E) is known: for any odd proper d>1 and any such odd g, if N has even positive E and d≤E<2d, then an omitted E forces t=(E−d)/g to be an odd gap of P(d/g). The case d/g=1 cannot occur in this target interval because E would equal odd d. A portable way to use g=gcd(d,σ(d)) for nonunitary d is to establish σ(d)|σ(N); for example, it suffices that v_p(d)+1 divides v_p(N)+1 for every p|d.

This normalized gap is necessary but not sufficient. Take N=43065=3³·5·11·29, E=270, and d=165=3·5·11. Then gcd(d,N/d)=3, so d is nonunitary, but σ(d)=288 divides σ(N)=86400. Here g=3, m=55 and t=35 is a gap of P(55), since its proper divisors are 1,5,11. Nevertheless N is semiperfect: 270=9+261. It is strictly primitive, with immediate-deletion deficiencies 630,2826,630,90 at 3,5,11,29. This d is an actual proper divisor but is not claimed to be the first failed cut.

An outside-divisor repair links this normalization to the exchange framework. If there is a proper divisor w|N with w<d, g|w, w∤d, and t−w/g∈P(m), then E is represented by the disjoint coins d, w, and g times a proper-divisor subset of m. In the control w=87 is an outside divisor, w/g=29 and t−29=6=1+5, yielding 270=165+87+3+15. At a first cut such w can be searched using the reduced exchange list; the condition is a sufficient repair, not a general reason that a repair must exist.
