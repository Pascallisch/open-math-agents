# Squarefree sole-3 deficiency six

Let K be odd, squarefree, 3|K, σ(K) supported on {2,3}, and 2K−σ(K)=6. Then K=15 or 1155. The 5-free case was already excluded by the finite shifted-smooth index caps and the incompatible 7/11/17 quadratic signs. For the remaining case write K=3U and U−1=2^α3^β. Since 5|U, reduction modulo 5 gives α≡β (mod 2).

If both are even, U=1+W². Every p|U is 1 mod4, hence p=2·3^b−1. The candidates 161,485,1457 are composite; overcounting all b≥7 geometrically gives

 I(K) ≤ (4/3)(6/5)(18/17)(54/53)/(1−3/(2·4373)) < 1.727.

Since I(K)=2−6/K, this forces K<23 and hence K=15.

If both are odd, U=1+6W². Each p|U satisfies (−6/p)=1, so p mod24 is in {1,5,7,11}. Every non-Mersenne p=2^a3^b−1 has a∈{1,2} and odd b. Overcount all allowed Mersenne lengths and those two geometric progressions. More explicitly, include 3,7,31,127 and shifted numbers for b=1,3,5,7, but discard 485=5·97 and, for a missing 7 or 11 respectively, discard that base. Let

 R=4/(3·8191)+9/[8(2·3^9−1)]+9/[8(4·3^9−1)].

The Mersenne length 11 is discarded because 2047=23·89; the first possible omitted odd length is 13. Multiplying the finite singleton factors by 1/(1−R) gives index <1.871 without 7 and <1.96 without 11. For K>150, I(K)>1.96, forcing 1155|K. If K=1155V, any prime p|V is >383, since I(1155p)>2 for p≤383. Excluding 511=7·73, 2047=23·89 and 485, all remaining reciprocal mass is at most

 T=4/(3·8191)+9/(8·4373)+9/(8·971).

Thus I(K)≤(2304/1155)/(1−T)<1.998. Exact δ=6 would then force K<3000, excluding any extra prime p>383. Therefore K=1155. At K≤150 only the squarefree candidates 3 or 3p occur in the 5-free case, and 3·5=15 is the unique δ6 case.

All estimates are arbitrary-rank and use rational geometric overcounts, not numerical search cutoffs. They establish a deficient-prefix classification, not nonexistence of all odd weird numbers.
