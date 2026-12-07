# R351 — arbitrary-height first-abundance overlap for every odd base pair

Let N=HPQ be odd abundant with distinct fresh odd primes p,q, P=p^a≤Q=q^b and N/q deficient. Let the proper H sums have a full interval [g,s−g], s=σ(H)−H, g≥1, and consecutive gap at most Δ. Assume
```text
max(p,q)Δ ≤ W=s−2g+1,   E=σ(N)−2N≥g.
```
Then N is semiperfect **for all such p,q**, including those equal to 3. An excess certificate uses no mixed p,q divisors except that we allow **one** mixed row Pq·d, d a proper H divisor, for the exceptional unordered pair {3,5}. Even for that pair no mixed row is needed when Q≥14P. No restriction on height, rank or relative block magnitude is imposed for the semiperfection conclusion.

This extends the conditional theorem R350 for p,q≥5. It still requires both the core center and the actual low endpoint E≥g, and does not imply that a qualifying core exists in every strict first crossing.

## Common operations

An optional proper H row at multiplier v has consecutive shift gaps at most vΔ. Its offsets include 0 and vs, so it extends an attained interval [g,U−g] to [g,U+vs−g] whenever vΔ≤U−2g+1. Starting with H, we can fold the pure p ladder through P, then fold the pure q ladder through any T=q^t≤Q. Each new shift gap is at most the multiplier of the preceding row times W, since max(p,q)Δ≤W. The first row of each ladder fits the initial interval; on each later step the available width is at least the preceding multiplier times W. The interval is at this stage
```text
[g, s(σ(P)+σ(T)−1)−g].
```
One may alternatively build all proper A divisors, A=HP, first. After the p ladder, the additional H p^j coins for 0≤j<a fit in increasing order as long as
```text
s(σ(P)−1) ≥ H[p^(a−1)−σ(p^(a−2))],
```
with σ(p^(-1))=0. This follows because 2g≤s and the adjusted threshold p^j−σ(p^(j−1)) increases in j for p≥3. The A proper center has length at least P W. Thus if T is the least q-power at least P, every q row v≤T fits this center, from T<qP and qΔ≤W. Unless explicitly stated otherwise use this T below. Put z=T/P∈[1,q).

We stop once the interval is wide enough to append the coin A itself and has total, before trimming the two fringes, at least σ(A)+g. This occurs in every construction below. All added q rows other than Pq·d use H divisors only. All are disjoint and all selected coins are proper N divisors. The target is forced into the interval by
```text
E=σ(A)+q E(N/q)<σ(A),    E≥g.
```
Its complement in the full proper-divisor list represents N. By abundance, we may throughout use
```text
s/H > 2(1−1/p)(1−1/q)−1,   s(A)/A > 1−2/q.
```
Using the exact index of a fixed finite P can strengthen the first inequality.

## Smaller block based at 3, terminal base q≥7

For a=1, s/H>(q−3)/(2q). Use just the proper H rows at 1,3,q. Their length is at least (q+3)s>2H for q≥7, so H fits, and then A=3H fits. This finishes because the extra q row contributes qs≥g.

For a≥2, the p-axis threshold, after division by σ(P)−1, is
```text
[p^(a−1)−σ(p^(a−2))]/[σ(P)−1]
     = (3^(a−1)+1)/(3(3^a−1)).
```
This is ≤1/6, and ≤5/39 for a≥3. For q≥11, s/H>(q−4)/(3q)≥7/33, so the proper A center is attained. Use the one pure T row. Its contribution to the width after the fringe penalty is more than
```text
A (1−1/P)(q−4)/(3q) ≥ A·8(q−4)/(27q) > 2A/q.
```
Hence A fits. No mixed row was used.

For q=7 and a=2, the exact index I(3²)=13/9 gives s/H>17/91>1/6. If a≥3 the bound s/H>1/7>5/39 is enough. The proper A center therefore forms in both cases. Use the one pure T row and all lower H q^j coins for 1≤j<t. They individually fit already after the T row because Ts>HT/7. Their combined addition to width, with the one fringe penalty included, is greater than
```text
A[(T−1)/(7P)+(T−7)/(6P)].
```
This exceeds 2A/7: for P≥81 compare T≥P and 13/42−55/(42P)>2/7; for P=9 or 27, T=49 and the inequality holds directly. Thus A fits here too.

## Larger block based at 3, smaller base p≥7

Now s/H>(p−4)/(3p)≥1/p, so the p ladder is wide enough for all lower whole-H p coins to make the proper A center. Also s/H>1/7. Use every pure proper H q row from 3 to T and let L₀ be the width before adding any H q^j coins. Since σ(T)−1=(3T−3)/2,
```text
L₀/A > 1/3 + (3T−5)/(14P).
```
Add H q^j in ascending order for 1≤j<t. The largest adjusted cost is H(T+9)/6, obtained by subtracting the already added powers from H3^(t−1). It fits because the lower bound on L₀/A exceeds (T+9)/(6P) by 1/3+(T−39)/(21P)>0.

After these additions the width ratio is greater than 1/3+(5T−13)/(7P). This is greater than 1 if P>39. For P∈{11,13,17,19,23} use T=27 and P≤23, and for P∈{29,31,37} use T=81 and P≤37. For P=7, T=9 and the exact I(7)=8/7 strengthens s/H>1/6; the width ratio exceeds 1/3+11/42+3/7>1. These are all smaller P since 7²>39. Therefore A fits, with no mixed row.

## The pair {3,5}, one mixed row

First fold the two pure proper H ladders through P,T. Then append the single mixed proper H row at Pq. It fits since the p ladder alone gives width at least PW≥PqΔ. Write L₀ for the resulting width. With s/H>1/15,
```text
L₀ ≥ [σ(P)−1+σ(T)−1+Pq]s.
```
For (p,q)=(3,5), L₀/A>(26+5z−11/P)/60>1/3, so append all lower p whole coins, H through Hp^(a−1). The new L₁/A>14/15+z/12−41/(60P). The greatest adjusted q cost for then appending H q^j, j=1,...,t−1, in ascending order is A(3z/20+5/(4P)). The margin at this largest cost is greater than (14−z−29/P)/15, positive when P≥9 and z<5. The resulting width ratio exceeds 14/15+z/3−29/(15P)>1. For the single smaller P=3, I(3)=4/3 implies s/H>1/5 and T=5, so L₀>23H/5>3H. All p-axis whole coins fit immediately.

For (p,q)=(5,3), L₀/A>17/60+z/10−11/(60P)>1/5, so the lower p whole coins fit. After those L₁/A>8/15+z/10−13/(30P). The greatest adjusted q cost is A(z/6+3/(2P)), giving margin greater than (8−z−29/P)/15, positive when P≥25 and z<3. After the q whole coins the width ratio exceeds 8/15+3z/5−29/(15P)>1. For P=5, exact I(5)=6/5 gives s/H>1/9 and T=9; L₀>32H/9. Append H, then 3H, then 5H=A. This settles both orientations. In each construction pure q rows exist, so the final endpoint after A is at least σ(A) as required.

When Q≥14P for the same pair, instead take the least q-power T≥14P and fold the pure proper H ladders up to P,T with no mixed row. The width is at least (P+T)s>15Ps>PH=A. Every H p^j coin through A fits, completing the pure-axis certificate.

## Actual first-crossing scope

The arithmetic margins above have a finite literal replay. Separately, for any two fixed distinct odd p,q and fixed heights a,b, there are infinitely many strict first crossings to which this conditional extension applies. The pair alone is deficient since the product of the two maximal odd-prime index factors is 15/8. Thus the core H can be tuned to hit the positive target log(2/(I(P)I(Q))) from just above. Use the already proved first-order prime-pair tuning and retain a dense shell of singleton primes of H in [R/2,3R/5], as in the R347 infinite construction. The fixed p,q are outside those growing ranges. The retained pairs supply a fine mesh o(1/R), the intermediate overlaps span ≫1/log R, and the far pool supplies a total larger than log 2. They tune the actual log index above log 2 by (1/(4R),1/(2R)). The singleton H deletion losses exceed 1/(2R), and the fixed p,q deletion losses are bounded below by positive constants independent of R. Thus the occurrences are strict first crossings. As before the H shell grows exponentially in R and has a polynomial proper center radius g; the full row fold attaches the rest of H with no change in g. Consequently the two fixed p,q satisfy the gap fit for large R, and E≥g. This gives genuine infinite instances at each pair of prescribed heights, not a proof that every first crossing admits such a core.

Director proof and exact bound replay, with independent First Abundance audit of the base-three thresholds, orientations, small endpoints and {3,5} mixed-row formulas. The [replay](base-three-margins.py) checks 480 exact arithmetic profiles; the unbounded scope is supplied by the analytical inequalities, not extrapolation from those profiles.
