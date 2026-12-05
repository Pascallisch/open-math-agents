# Three fresh bases at the first failed lattice fold

December 5, 2026. Director and Team Nonexistence. This reduces a lattice-complete branch, not the unrestricted problem.

Let M be an odd deficient number with least prime 3 and even σ(M). Assume M is complete on the G-lattice, where G divides M and σ(M). Write m=M/G≥9 and d=(2M−σ(M))/G. Let p<q<r be distinct fresh odd primes and suppose the soft fold at p fails. If some M p^a q^b r^c is abundant, then d is either 2 or 4.

## From arbitrary deficiency to 2, 4 or 6

Put b₀=(σ(M)−M)/G=m−d. The proper divisor M/3 gives b₀≥m/3, so the second soft inequality is automatic, and failure implies p≥m−d+2. Also d is even and m≥3d/2. Saturating the three index factors, then using q≥p+2 and r≥p+4, yields
```
2 < (2−d/m) p/(p−1) · q/(q−1) · r/(r−1)
  < (2−d/m) (p+2)/(p−1).
```
The last inequality follows from p(p+4)<(p+1)(p+3). Hence d(m−d+4)≤d(p+2)<6m. When d≥10, the left term minus 6m is at least d(d−10)/2≥0. For d=8, m is odd and at least 13. The componentwise least odd relaxation (m−6,m−4,m−2) maximizes the saturated ratio. The numerator of that ratio minus 2, over the positive denominator m(p−1)(q−1)(r−1), is −2m³+42m²−238m+384. At m=13+t this is −6−160t−36t²−2t³. So d=8 is impossible.

## Deficiency six, m≥33

Since m divides M, m is not a fresh prime. Thus p≥m−4 and, except for (m−4,m−2,m+2), every allowed triple is componentwise at least one of
```
(m−2,m+2,m+4), (m−4,m+2,m+4), (m−4,m−2,m+4).
```
The saturated-index numerator differences divided by 2 are respectively −(m−3)(7m+16), −5m²+31m+96, and −(m−3)(m−32), each negative at m≥33. Only the exceptional triple needs consideration.

If two exponents are one, saturating the third maximizes the index when the smallest p is the repeated one. Indeed the multiplier from changing a singleton factor into its saturation is x²/(x²−1), decreasing in x. At p=m−4, q=m−2, r=m+2 the cleared numerator of this largest index minus 2 has sign
```
(m+16)qr−p(q²+r²−1) = −(m+1)(m²−25m+36) < 0.
```
It follows that any abundant completion contains an exponent corner (1,2,2), (2,1,2), or (2,2,1). Each corner has an exact normalized excess with the following packet identity.
```
e122 = 20m³−8m²−232m+378
     = 2+3r²+qr²+3q²+17q²r+pr+25pq+2pqr.
e212 = 28m³−36m²−376m+546
     = r+r²+3qr²+p+pr+8pr²+16pqr+26p²+p²r.
e221 = 44m³−332m²+824m−702
     = 2+4q²r+4pr+3pqr+27pq²+10p²q.
```
A coefficient at a row of weight w denotes a sum of proper M divisors scaled by w. Every coefficient is at most 27≤m−6, so completeness on the G-lattice supplies each packet. All the rows in each identity are disjoint, and all their selected divisors are proper. The polynomial identities follow by expanding (2m−6)∏(1+u+⋯+u^e)−2m∏u^e. Positivity follows from the sums of packets. Thus every corner is semiperfect, and so is every multiple.

## Deficiency six, 9≤m<33

The exact replay [three-base-replay.py](three-base-replay.py) considers all relevant saturated prime supports, and gives an independently reproducible finite proof for this part. It enumerates increasing odd primes p≥m−4, deleting m from the prime list. It can stop a p loop once replacing all three factors by p/(p−1) fails to make the ratio exceed 2. For the q loop it substitutes q/(q−1) for the last two factors and similarly stops; for r it uses the exact saturation bound and stops. These tests decrease monotonically with the loop variable, including when it is composite. No finite prime cutoff is assumed.

For each surviving support, maintain the normalized saturated abundancy divided by 2, reduced by the exact factors (1−u^(−e−1)) for the exponents already fixed. If that limiting value is at most one, discard the branch. Otherwise choose the first B≥1 such that fixing all free exponents to B gives abundance. This search terminates by convergence to a limit above one. The all-B corner covers all vectors with every free coordinate at least B. For every other vector some free coordinate is less than B, so recurse over each free coordinate and each of its values below B. The depth is bounded by three. Componentwise minimization yields the complete minimal abundant antichain.

The outcome is 10 saturated supports and 19 minimal abundant corners. Represent the normalized excess at each corner by the following independently scaled old-row digits: [0,m−6]∪[m,2m−6] for each nontop divisor row and [0,m−6] for the top row, where the full M coin would not be proper. The integer bitset calculation finds all 19 excesses. These normalized controls need not be realized as actual M; the relaxation only expands the cases tested. This proves the remaining d=6 cases at every exponent.

## Consequence and limit

At a first failed soft fold, a candidate with exactly three bases remaining is restricted to normalized deficiency two or four. In the certified 3-lattice subclass the same wake's [two-base theorem](two-base-closure.md) also excludes all first failures with fewer than three remaining bases, at any positive exponents. The three-base proof above itself needs no ordinary subset-sum-spacing hypothesis or G=3. It does not control first failures with four or more bases remaining and does not solve the d=2 or d=4 three-base cases.
