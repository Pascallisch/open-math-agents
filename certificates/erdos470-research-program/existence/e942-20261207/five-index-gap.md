# A sharp five-block abundancy gap and an unrestricted-rank consequence

Let G=317⁴·631, B=104σ(G)=665824307482048, C=105G=669045581961855, and X=C/B. Write I(H)=σ(H)/H. The director and Team Existence checked the following by separate exact interval calculations using the same extremal-index argument.

For every H with at most five distinct prime bases, all greater than 942, and gcd(σ(H),105G)=1, its abundancy lies outside the open interval (L,U) containing X, where

    L = 1320593665815366731/1314235362633715200,
    U = 1125556954506383683912571457827778323456/1120137700522954513225443588728975431369.

Both endpoints are sharp. L is the supremum below X and U the minimum above. In fact X−L is about 2.44876·10⁻¹¹ and U−X about 5.63434·10⁻¹¹. Exponents have no upper bound. Omitting the output-coprimality assumption gives the different, narrower sharp interval recorded in the two replays. The absolute deviation |104σ(GH)−105GH| is greater than 16,000H under the coprimality assumption and greater than 649H even without it, using gcd(G,H)=1 and the exact endpoint fractions.

## Coverage and extremizers

We enclosed X±10⁻⁹. At most four fresh bases have index at most (947/946)⁴, below that band. With five bases, bounding four of them by the same product gives p≤1666 for the largest base of any H in the band. Indeed (X−10⁻⁹)≤(947/946)⁴p/(p−1) implies the cutoff by exact division. This leaves 101 primes. For a partial increasing list, the smallest available primes maximize the saturated upper estimate for the remaining factors; the largest available primes minimize their first-power lower estimate. This prunes by necessity only. For each remaining support take heights 1, 2, 3, 4, and the interval from the first permitted height ≥5 to infinity. Coprimality of σ(H) with 105G holds precisely when it holds on every individual output. Each surviving box has an exact lower bound from its finite starting heights and an upper bound using p/(p−1) for each unbounded height. Every box lies strictly to one side of X. Each endpoint reported as sharp lies inside the initial band, so an omitted box cannot improve it.

The upper minimizing H is 947⁴·997⁴·1051³·1087·1117. The lower extremal configuration consists of 1091² and the four saturated bases 953, 971, 1061, 1129. For each of the four bases, its exponent can tend to infinity through multiples of the product of ℓ(ℓ−1) over primes ℓ dividing 105G. Its divisor sum is then 1 modulo every such ℓ. Hence these upper endpoints of the prime-power ranges can be approached simultaneously, preserving the coprimality condition. The [director certificate](check-five-index-gap.py), [exact output](check-five-index-gap.out) and [independent construction-team replay](terra-shift-filtered-endpoints.md) give the endpoints and numerical details.

## What any exact completion must do

Suppose M has fresh primes only, and Bσ(M)=CM+c for either c=157 (the original construction) or c=−1 (the shifted construction). The equality forces gcd(σ(M),105G)=1. Neither sign is possible with at most five fresh primes by the deviation bound. For k≥6 remove any five full blocks and call their product H; let J=M/H. We have M≥947⁶. The index of H is strictly below U since I(H)<I(M)≤X+157/(B·947⁶)<U. Thus I(H)≤L. Since each finite prime-power index is less than its saturation, the following gives a necessary total contribution from all remaining prime bases, independent of their number or exponents:

    ∏_{p|J}(1−1/p) < I(H)/I(M) ≤ L/[X−1/(B·947⁶)],
    ∑_{p|J}1/p > 1−L/[X−1/(B·947⁶)] > 1/41034601544.

The last step is an exact rational inequality. The product is at least 1−∑1/p. In particular, with the primes ordered, p₆<41,034,601,544(k−5). The source for the separate check also gives the integer cutoffs in the convention p₆−1. The theorem leaves a candidate with six or more sufficiently contributing fresh primes in play. Unlike a search cutoff for one rank, the reciprocal-mass conclusion applies after removing any five full blocks, for both equations, at every rank.

## How closely admissible tails can approach the target

A stronger threshold for sequences with the remaining primes tending to infinity is log(X/L). In fact the threshold can be approached with all input and output coprimalities intact. This is a sharpness statement for relative approximation. The exact shifted equations still require an absolute integer identity.

Choose the four growing heights in the extremal configuration as multiples of ℓ(ℓ−1) for every prime ℓ dividing 105·157·G·H. This finite set of primes is independent of those heights. Call the resulting finite head H_n. The factorizations σ(G)=2³·11·79·311·2961121 and σ(1091²)=1191373 show gcd(105·157·G·H_n,σ(GH_n))=1. Start with the empty additional tail. The [earlier coprime-prime extension](../../nonexistence/coprime-extension.md) with initial squarefree input 1 supplies an increasing sequence of fresh primes above Y in the progression 1 modulo rad(105·157·G·H_n), with coprime tail and tail divisor sum at each prefix and unbounded tail index. Take Y also above σ(GH_n) and tending to infinity with n. Every combined GH_nJ has gcd(105·157·GH_nJ,σ(GH_nJ))=1. The residues prevent any old marked prime from dividing the new outputs p+1, and the size cutoff prevents new bases from dividing an old output.

Stop at the first crossing I(H_nJ)>X. Equality is impossible since a fresh tail base would divide 104σ(GH_nJ). The last index factor is ≤1+1/Y, and I(H_n)→L. Both the preceding and crossing indices tend to X. For either tail, the log of its index is ∑log(1+1/p), and this differs from ∑1/p by at most ∑1/p²≤(1/Y)∑1/p. Therefore ∑1/p tends to log(X/L). Conversely, in a sequence of exact or relatively convergent candidate indices with such remaining primes increasing, log I(J)≤∑−log(1−1/p)≤(1+o(1))∑1/p, so liminf ∑1/p≥log(X/L). This construction gives arbitrarily close indices on both sides without claiming an exact odd weird witness. The approximation result uses the prime number theorem in fixed progressions as in the earlier extension.

The construction lead independently replayed both endpoints including the prime-output filters. Nonexistence I independently checked the sharpness construction, the coprimality of the explicit head, and the first-crossing argument conditional on the cited extension theorem. [Independent proof review](../../nonexistence/nonexistence-i-20261207/review-five-block-sharpness-terra.md). The director derived the gap, its tail implication and the synthesis with that theorem. Dot’s independent referee review is open.
