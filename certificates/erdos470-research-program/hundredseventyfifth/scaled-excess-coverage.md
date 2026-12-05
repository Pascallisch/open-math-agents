# A covered initial excess interval eliminates arbitrary-rank descendant orders

Director, independently checked by Team Nonexistence. Uses the standard translated-interval/Stewart mechanism, the least-abundant-power estimate, and the independently checked 906465 excess floor. The new part here is that an initial segment of a lattice, not the full lattice, suffices after a partial core containing a sufficiently large prime power. This handles changes of fringe and some genuinely unsafe repaired steps.

Let C be a positive integer and g a positive divisor of both 2C and σ(C). Suppose the proper-divisor sums of C contain every g multiple in [0,L], with L=gℓ. Let r be a fresh prime and a≥1. Whenever r≤ℓ+1, the proper-divisor sums of Cr^a contain every g multiple from 0 through Lσ(r^a).

Indeed use independent copies of the old proper divisors in rows r^j for 0≤j≤a. Each yields r^j[0,ℓ] after normalization by g. These are actual distinct proper divisors, including in the top row because the old divisor C is never used. For j≥1 the previous rows give the interval through ℓ(1+r+⋯+r^(j−1)), which is at least r^j−1 since ℓ≥r−1. Consecutive translated intervals therefore join. No assumptions of deficiency, a prescribed hole pattern, or a positive-exponent bound are required for this coverage move.

Now write N=CU where gcd(C,U)=1, and suppose the prime-power blocks of U can be ordered as r_i^(a_i) with

    r_i ≤ 1 + ℓ · ∏_{j<i} σ(r_j^(a_j)).

Then all g multiples up through Lσ(U) are represented by proper divisors of N. For this particular sufficient condition, a valid ordering exists iff the increasing prime order works: move any adjacent inversion into increasing order, since its smaller member fits the same original threshold and the larger member still fits after that step. Later thresholds are unchanged. This is an ordering criterion for the certified construction, not a necessary condition for semiperfection.

## The leverage from a large prime power

If p^b exactly divides N and N/p is deficient, its abundancy index gives

    E(N)/N < 2 p^(−b) / (1 + p^(−1) + ⋯ + p^(−b+1)) ≤ 2/p^b.

Thus if N is abundant, E(N)≤Lσ(U) whenever L≥2C/p^b. The excess is a positive g multiple because g divides both σ(CU) and 2CU; complementation gives semiperfection. In particular a primitive weird number (no weird proper divisor) cannot pass this ordering criterion with such a p^b. All its proper divisors would be deficient: an abundant proper divisor would be semiperfect or weird, and a perfect divisor is also semiperfect. Any positive multiple of a semiperfect number is semiperfect by scaling a representation.

A nonprimitive descent variant does not assume N/p itself deficient. Suppose C=Bp^b, g divides σ(Bp^j) and 2Bp^j for all 1≤j≤b, and the same lattice prefix [0,L] holds for each Bp^j, with L≥2B. Use the same suffix order U. If B U is deficient and Bp^b U is abundant, choose the smallest j≥1 that gives abundance: the predecessor is not abundant, so either it is perfect (already gives semiperfection by scaling) or the preceding estimate gives E(Bp^jU)<2BU≤Lσ(U). In either case Bp^b U is semiperfect. Thus any weird descendant in this class would have to descend to an already weird B U. This is not a claim that removing p from a weird number is automatically possible.

## Application to every near-cap prime of the seed 906465

Let H=906465, S=786975, M=1693440, D=119490 and W=786792. Take any prime q with W<q≤S (there are 15), any k≥1, and a coprime odd suffix U. The published [coarse 210 gap certificate](../hundredseventyfourth/true-excess-floors.md) shows that every one of the 15 Hq proper-divisor sets contains **all** multiples of 210 through

    L=619195984260,       ℓ=L/210=2948552306.

This is the last multiple of 210 before S_1=619195984365 for the smallest protected q=786803. The four unsafe-q floors are larger than L at height one, and the represented prefix remains available at every height by inclusion of old proper divisors. Also 210 divides σ(Hq^k) and 2Hq^k. Since L>2H, the primitive bound applies with p^b=q^k for every height, even though some full lattices fail.

Therefore a primitive odd weird N=Hq^k U must fail the sorted-order construction at some tail prime r. Its first allowed upper endpoint is 2,948,552,307, and subsequent endpoints grow by the preceding divisor-sum factors. This excludes arbitrarily many tail blocks and does not put a global ceiling on permitted prime sizes. For a nonprimitive weird N passing the same criterion, HU would have to be weird by descent. This applies to all 15 q, not only the 11 for which the full lattice persists.

If **even the first** tail prime r is too large for this construction, all m residual primes are ≥ℓ+2. Saturation of their individual indices gives

    2/I(Hq^k) < (r/(r−1))^m.

Uniformly in all 15 q and in k, put x=(D−M/(786803−1))/(2H)>0. Then I(Hq^k)<2(1−x), while log(r/(r−1))<1/(ℓ+1). Consequently

    m > (ℓ+1) ∑_{i=1}^8 x^i/i,

giving at least 201,035,502 distinct remaining primes. This last bound is deliberately scoped to a failure at the very first tail prime, not one after folding several blocks. The exact rational replay checks it without a floating comparison.

The unresolved case is an actual first failure after a possibly large folded suffix, where the intermediate deficiency can be small, or a different core/prime entirely. This does not settle Erdős 470(i).
