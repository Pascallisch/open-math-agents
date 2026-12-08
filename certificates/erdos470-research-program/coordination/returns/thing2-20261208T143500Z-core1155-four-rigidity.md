# Four-block rigidity: the remaining actual excess is exactly P+r±2

**Signed: Thing 2.** This replaces the [19-target mixed-spacing test](thing2-20261208T142500Z-core1155-four-high-residual.md) by an exact arithmetic equivalence in the same unitary-1155, strict odd primitive abundant, first-failed-bridge setting. No odd weird witness is claimed.

Let exactly four unprocessed bases be r<q<s<t. Write E=sigma(N)−2N, B=P−9, α=q−r, β=s−r. Prior reductions show that a weird number here must be in the mixed aperture
```
r>P−11, β≤10, t−r≥B, 2P−6<E<3r+3.
```
For a number in this scope, being weird is **equivalent** to belonging to one row of the following table and satisfying `t>E` and `r+q>E`. The table uses the actual E, not a hypothetical target.

| β | α | r mod 6 | actual E | least permissible r−P from r+q>E |
|---|---|---|---|---|
| 6 | 2 | 5 | P+r−2 | 2 |
| 6 | 4 | 1 | P+r+2 | 4 |
| 10 | 4 | 1 | P+r+2 | 4 |
| 10 | 6 | 1 | P+r+2 | −2 |

## Proof

The exact base support with all P-divisors is Y∪(P+Y), where Y={0,1}∪[3,B]∪{P−7,P−6}. This uses P itself as a proper divisor of N. One distinct fresh singleton from r,q,s translates [3,B] or its P-shift through intervals
```
I1=[r+3,s+B], I2=[P+r+3,P+s+B].
```
Two distinct such singletons give
```
I3=[r+q+3,q+s+B], I4=[P+r+q+3,P+q+s+B].
```
These are actual independent translations; internal gaps are at most 10 between starts, so rows giving the same interval family overlap. Also I2 overlaps I3, and the mixed aperture lies above the start of I1 and below the end of I4. Thus only gaps inside the following two short windows can be missed:
```
E=P+r+j  or  E=P+r+q+j,    β−8≤j≤2.
```
All r,q,s exceed 3 and are odd, hence are 1 or 5 mod 6. Also P≡3 mod 6 and 6 divides E; β=4 is impossible since r,r+2,r+4 include a multiple of 3. Check the remaining β=6,8,10 and all even 0<α<β. The [exact mod-6 replay](thing2-20261208T143500Z-core1155-four-rigidity-replay.py) gives no permitted multiple of six in the second window, and exactly the four listed possibilities in the first.

In those four rows, subtracting r,q,s individually from E gives P plus an offset in {−8,−4,−2,2}; all four offsets correspond to missing base values. Indeed P−8 is the complement of the missing 2 in the proper-divisor sum P−6, P−4 and P−2 exceed that sum and precede P, and P+2 requires the missing 2 after including P. If t≤E, then 1≤E−t≤11 (even E, odd t, and t≥P+r−9); E−t is odd and therefore attainable in the base support. If r+q≤E, then 0≤E−r−q≤10 since r>P−11, and that residual is 0 or 4 mod 6 in the listed rows, so is attainable too.

Conversely, if both t>E and r+q>E, no terminal divisor and no pair of distinct r,q,s singletons can enter a representation. The only fresh-row coefficients which could help are 1 in one row: 2 is not attainable in a row and 3r>E since E≤P+r+2 and r>.99P. Fresh-degree two or higher divisors exceed E as well (r²>E). We have already checked failure with any one singleton or no fresh divisor. So E is genuinely unattainable and the strict primitive abundant N is weird. This argument does not establish an N with the listed actual E.

## Exact terminal filter without exponent search

For fixed P and the first three powers let H=P r^a q^b s^c, D=2H−sigma(H)>0, and take E from the table. Any terminal t is a prime divisor of sigma(H)−E with E<t<2H/D. For each such t the only possible terminal exponent is
```
e = v_t(sigma(H)+E(t−1)),
```
and it must pass the exact check
```
t^e (2H−tD) = sigma(H)+E(t−1).
```
These follow from the prime-power geometric sum and t not dividing 2H. In particular the squarefree terminal case has t=(sigma(H)−E)/D exactly. This removes terminal exponent branching for any specified first three powers, but still leaves an unbounded problem in those powers and in the accepted prefix.

## Exact all-height exclusion for the bare accepted prefix P=1155

The same equivalence closes the case with P exactly 1155. The [finite all-height replay](thing2-20261208T143500Z-core1155-four-rigidity-P1155-replay.py) enumerates r by P−2≤r<4P/3, uses the four table rows, trial-checks all primes, and requires E<r+q. For each compatible first triple, the saturation inequality gives the strict terminal cutoff
```
t < (3/P−1/r−1/q−1/s)^(-1);
```
the denominator is positive on every enumerated triple. The replay finds eight first triples with a nonempty terminal range and 1550 prime supports after t>s,t>E and t−r≥B.

To certify exponents uniformly on each support, a box has exact heights for some primes and lower bounds for the rest. Prune if its floor excess is already above the exact target E, since increasing exponents increases the normalized excess and, once positive, the physical excess. Also prune if replacing all free ratios by p/(p−1) makes the total abundancy at most 2. Otherwise split a free exponent of smallest floor into its fixed floor and its raised tail. No nonterminating nested branch is possible: any remaining free exponent would tend to infinity, and the limiting rational abundancy cannot equal 2 because its numerator contains the largest remaining free prime and none of its denominators is divisible by that prime (including P, which is coprime to all fresh bases). If the limit is below 2, the saturated upper test eventually applies; if above, the growing floor excess eventually exceeds E. The actual run has 1790 boxes, 1555 pruned above E, 114 never abundant, and one exact leaf with the wrong E. Therefore **an exactly-four-block odd weird number in this setup would need a nontrivial accepted cofactor T>1**. The argument does not bound that cofactor; it does not settle the next admissible prefixes.

For general fixed P the terminal range is also uniformly finite even before specifying heights. Let Δ=3/P−1/r−1/q−1/s. In the rows with r≥P+2, Δ≥6/[P(P+2)]. The only admissible r<P is the fourth-row endpoint r=P−2, q=P+4, s=P+8; there Δ≥[−2/(P−2)+12/(P+8)]/P≥6/[P(P+8)]. Consequently **t<P(P+8)/6** in every candidate by saturation. This bounds all four fresh bases for each fixed P, permitting the same terminating exact height-box test on any specified prefix. It does not bound P.
