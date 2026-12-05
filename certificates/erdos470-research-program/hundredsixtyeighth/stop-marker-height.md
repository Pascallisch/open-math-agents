# A fixed-rank height bound linear in the shifted-index residual

5 December 2026. Director argument, independently checked by Team Nonexistence. The sorted-event scheme uses the same type of geometric saturation and correction events as [Dot’s checked omission bound](../hundredsixtyseventh/dot-r2b-review.md). The crucial change is a stopping marker and a different obstruction to exact intermediate equality. No claim of priority over the general literature on bounded-rank abundancy is made.

Let n>1 be odd with r distinct prime factors, and let u/v>0 be in lowest terms with v even and gcd(n,u)=1. Put d=vσ(n)−un. Then d≠0, because the denominator of the reduced σ(n)/n is odd. Define
\[
 A=\prod_{p\mid n}\frac p{p-1},\qquad
 B=1+vA\left(r+\sum_{p\mid n}\frac p{p-1}\right).
\]
Then
\[
 n\le |d|\, B^{2^{2r}}.
\]
One can replace A and the sum by the product and sum for the first r admissible odd input primes (in particular omit primes dividing u). A simpler uniform replacement is B₀=1+(5/2)vr(3/2)^r. Neither estimate bounds r.

## Proof

Set Y=n/|d|. If Y<1 the estimate is trivial. For each p^e∥n put a saturation of factor p/(p−1) at height p, and its correction of factor 1−p^(−e−1) at height p^(e+1). In sorted order these m=2r positive-factor events take the starting rational 1 to σ(n)/n. Insert a marker at real height Y; it represents the final additive correction −d/(vn), of absolute size 1/(vY). Stop at the marker and never use the value of a prefix after it. Tie order is immaterial.

Before the marker each partial index is different from u/v. If an active block exists, let P be the largest prime whose saturation has occurred but whose correction has not. In the rational product before reduction the active block contributes P in the numerator. Other active denominators p−1 are smaller than P, while completed blocks have denominators which are powers of different prime bases. Thus P survives in the reduced numerator and cannot divide u. If no block is active the denominator is odd, unlike v. In both cases the absolute gap to u/v at a prefix is at least 1/(vF), where F is the product of the earlier event heights. This is a bound on the denominator, not a divisibility claim.

Let X be the next height, including the marker if it comes next. All remaining heights, including Y, are at least X. Every partial index is at most A. The absolute change at any remaining saturation at prime p is at most A·p/(p−1)/X, and each remaining correction costs at most A/X. Including the marker 1/(vY), the total possible change is at most B/(vX). The final corrected sum is exactly u/v, so 1/(vF)≤B/(vX). Thus X≤BF, and after any prime event F_new≤BF². At most 2r prime events occur before the marker, so its height is at most B^(2^(2r)), proving the claim. Sorting the anchor heights and permitting real Y do not affect the denominator bound for prefixes before Y.

## Application

For 3∥N, write N=3H and E=σ(N)−2N. Then 2σ(H)−3H=E/2 and gcd(H,3)=1. For H>1 the theorem gives an explicit linear bound on H in E at every fixed distinct prime count, in particular E=2 and E=14, without assuming any of the square-core or exterior-parity conditions of the [separate exact closure](e14-square-core-at-least-three.md). The bound is too coarse for a direct numerical census at current ranks; the reusable point is effective finiteness of that signed residual at fixed rank, without any odd-perfect-number hypothesis.
