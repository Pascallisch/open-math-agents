# Two actual matched-deficiency extensions and concrete lopsided controls

Director and Team Nonexistence, December 5. Neither matched prefix is abundant, and both lopsided abundant test numbers below are explicitly semiperfect. These examples verify that the new theorem's hypotheses are realizable; they are not odd-weird witnesses.

## Constructing the matched prefixes without an unbounded prime search

For a fixed certified anchor X=GK of deficiency 2G, the exact equation for a fresh singleton pair U=pq is
```
(p−K+1)(q−K+1)=K(K−1)+1.
```
Both factors are positive: if both were nonpositive, using p,q≥3 bounds their product above by (K−4)², below the target. Therefore every fresh pair is obtained by taking positive complementary divisors of the fixed target, then keeping distinct fresh primes. We used the already certified [16 anchors](../hundredtwentieth/alternate-transfer-seeds.md), not a prime-height grid. The [exact replay](actual-matched-controls.py) found only these two pairs on the 16 fixed anchors, for this singleton-pair question only.

| X | G | p, q | matched deficient Y= Xpq | actual center radius |
|---:|---:|---:|---:|---:|
| 9405 | 45 | 211, 14699 | 29169504045 | 8 |
| 532455 | 231 | 4561, 4657 | 11309651426535 | 3 |

The root divisor bitsets check exact center and isolated holes. In each case both extension steps satisfy 2p≤W and p·s+W≥M in the established small-scale fold at the running root M. Thus the ordinary center is proved without trying to construct a trillion-bit set. Direct multiplication independently gives D(Y)=D(X)=2G. Each pair includes a prime below X, and the replay also finds a literal sum splitting the old seam. Both Y meet the size assumptions of the [general two-terminal theorem](rank-free-seam-transfer.md).

## An actual old-window test, not merely a near-boundary synthetic calculation

For X=9405, Y=29169504045, take P=648211693 and Q=852288057370489, both prime and fresh. The ratio Q/P is larger than (X−2G)/2 and the first terminal base violates the ordinary cap. Then
```
N=16115074180713856542359180994762465,
E=6096430955070=P X−17595,
d=d₀(P−Y/G+1)=44370.
```
So the exact E lies strictly in the **old nominal inverse interval** (PX−d,PX). The interval was never sufficient for weirdness: it also required the old seam to be empty, and this example demonstrates why. In fact X−1=9404 is a sum of proper-Y divisors, namely
```
5,9,11,15,33,45,55,57,95,165,171,209,285,495,627,855,1045,1881,3135,211 .
```
Multiply those 20 distinct coins by P and add these ten unscaled proper-Y divisors:
```
530354619,102349137,15360455,104445,20889,4009,495,45,3,1 .
```
The latter sum to 648194098 and the combined sum equals E exactly. The two lists of scaled and unscaled coins are disjoint by freshness. Therefore this actual N is abundant and semiperfect. It stress-tests the old nominal gap rather than just falling below it.

Team Nonexistence independently found another low-excess lopsided example on the same Y: P=648211211, Q=38197978871270381, both fresh prime, with excess 18810 and a 22-coin explicit certificate included in the replay. The arithmetic, primality, distinctness, properness, factor supports, and exact equality are independently checkable in both controls. The proof does not assume a priori that a matched prefix exists; these fixed examples demonstrate existence of such prefixes.
