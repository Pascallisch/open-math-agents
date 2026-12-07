# One mixed row, at least four mixed divisors

7 December 2026. This revisits the director's requested physical split of the earlier strictly primitive control N=62295300628704927. The input and the eight-mixed-coin witness were preserved in `two-row-packet-control.py`; `two-block-count-obstruction.md` froze the split. There is no claim of weirdness or of an exact minimum coin count.

Let A=173658037=7·43·67·79·109 and B=358723971=3⁴·19·31·73·103. The actual excess is E=944348085822146. A divisor of N is *pure* if it divides A or B, and *mixed* if its unique coprime factorization ab has a|A,b|B,a>1,b>1. A mixed A-row fixes a and permits all corresponding divisors ab. All coins are distinct proper divisors.

The total of the union of the pure divisors is exactly

    P=σ(A)+σ(B)−1=806615039,

where 1 is subtracted because it occurs in both blocks. Consequently, if a physical E witness uses k mixed coins, those mixed coins have sum in [E−P,E]. This simple magnitude filter is valid for any abundant N with a coprime split, independent of completeness or exponent bounds. It does not replace the proper-divisor condition or force any witness.

For this specific input there are 2438 eligible mixed coins ≤E. An exact targeted check proves that no sum of one, two or three *distinct* such coins lies in the interval [E−P,E]. Thus any physical witness needs at least four mixed divisors. The pre-existing witness has eight mixed and two pure divisors, giving

    4 ≤ minimum mixed-divisor count ≤ 8.

The checker sorts the full physical mixed-divisor list, uses binary search for the two- and three-coin interval, and verifies strict primitive abundance by all maximal deletions. It performs no rank or parameter sweep. This lower bound concerns coins, not rows.

In fact the minimum number of mixed A-rows is exactly **one**. Let a=1593193, a|A, and take ab for the following 23 distinct B-divisors b:

    19, 73, 513, 5913, 112347, 258633, 609039, 699267,
    1160919, 1285749, 1638009, 2097801, 3482757, 3857247,
    4428691, 4914027, 6293403, 11571741, 13286073, 18880209,
    39858219, 119574657, 358723971.

Together with the pure divisors 7, 469 and 18880209 these sum exactly to E. Every listed coin is an actual proper divisor and no two coincide. Zero mixed rows is impossible because E>P. Note that the pure coin 18880209 and the mixed coin a·18880209 are different divisors. Thus counting row indices and counting coins yield genuinely different answers here.

The companion `mixed-row-coin-certificate.py` is the exact, reproducible receipt for every numerical assertion and the full 23-coin row. The lower-bound interval is only necessary: no converse or unrestricted odd-primitive theorem is asserted.
