# R347 — two optional first-abundance rows without a separation requirement

Let N=Hpq be odd abundant, with fresh distinct odd primes p<q and Hp deficient. Write s=σ(H)−H and E=σ(N)−2N. Suppose the proper-divisor sums of H contain the integer interval [g,s−g], g≥1. Set W=s−2g+1. If
```text
gp≤W,      gq≤W+ps,      E≥g,
```
then N is semiperfect. In fact E is represented using only proper H divisors scaled by 1,p,q, with the two optional extra coins H and pH. No H divisor scaled by pq is needed. The p,q separation can be arbitrarily small relative to p, and H can have arbitrary prime powers. If q≤p(p+1), the second fit is already implied by the first. Only the single deficient direction Hp=N/q is used.

## Proof

By symmetry of the proper-divisor bag, its attainable sums have consecutive gaps at most g: within the middle they differ by one, and the two end intervals each have length g. Add the optional proper H row scaled by p to [g,s−g], joining all translates because their starting offsets differ by at most gp≤W. The new attained interval is [g,(p+1)s−g]; the row at q then joins because gq≤W+ps. These rows are disjoint by coprimality, and their joint interval is [g,(1+p+q)s−g].

Now add H and pH, which are distinct proper divisors outside these rows. The interval width before the two coins is (1+p+q)s−2g≥(p+q)s since s≥2g. Abundance of Hpq gives
```text
s/H > 2pq/((p+1)(q+1)) − 1.
```
It follows that (p+q)s>(p−1)H for all odd 3≤p<q. For p=3 use q≥5 and the lower ratio 1/4; for p=5 use q≥7 and the lower ratio 11/24. For p≥7 the ratio is greater than 1−4/(p+1)≥1/2 because q>p. So H fits the current interval, and the extra width H makes pH fit too. An optional coin that fits extends the right endpoint by its value, leaving the lower unchanged. We obtain
```text
[g, (1+p+q)s + (p+1)H − g].
```

For the actual target let δ=H−s. Deficiency of Hp is δp>σ(H)=H+s. The exact excess and the gap to the untrimmed upper end are
```text
E = (1+p+q)σ(H) − δpq,
(1+p+q)s+(p+1)H−E = δpq−qH > qs.
```
Since qs≥g, the attained interval contains E. Complement the selected coins among all proper divisors of N to represent N itself. Finally, if q≤p(p+1), gq≤(p+1)gp≤(p+1)W≤W+ps, proving the claimed automatic fit.

## Comparison and positive controls

The [first-abundance specialist's original strengthened-placement result](../first-abundance/separated-optional-row-family.md) uses just the three proper H rows and no H or pH coin, at p≥11 and q≥2p. It provides a genuine infinite strictly primitive squarefree family by reserving a dense shell and tuning the actual log index. The proof uses only the needed first-order prime pair increments, at singleton height. Each such increment comes from the derivative of log(1+1/t), as in the cited finite-difference argument. The larger increments are covered in successive tiers by the earlier tier's total length. Selecting one representative per pair yields enough distinct primes to invoke the dense-shell proper-center theorem. The displayed exact fold recovers the full proper H center and each deletion decreases log index by more than the tuned excess over log 2. The director independently audited the underlying argument and the exact control.

For the relaxed case q<2p, take N=182325=825·13·17, E=10326. Every prime-direction predecessor is deficient. The proper H bag for H=825 contains [23,640] and its sum is 663. One exact certificate uses the optional coin H and no pH:
```text
10326 = 825 + 17·521 + 644
521 = 1+5+75+165+275
644 = 1+15+25+33+55+75+165+275.
```
The marked coin is not asserted to be necessary in this example. The replay checks both the original separated example and this unseparated one. The infinite construction can also put the two distinguished primes in disjoint fixed-proportion subintervals of [R/4,R/3] to force q<2p. This modification merely changes the starting index by O(1/R); it retains every numerical stage of the prime-pair argument and yields infinitely many unseparated controls, not an unrestricted proof.

A stronger close-prime control from the specialist has H=9675, p=11, q=13. Its E=211926 exceeds even the full sum 201425 of the three proper rows and that sum plus H, 211100. The pH coin suffices, as 211926=11H+11·4828+13·4000+393. The coefficient sums are certified proper H-divisor sums. Here Hp is deficient by 66, but N/5 is abundant, so this is a control for the weaker stated hypothesis and is not a strictly primitive example. [Audit and replay](../first-abundance/two-row-whole-core-extension-audit.md)

When E<g or the row fit fails, this method does not settle the candidate. It also does not prove that all least candidates have two prime factors of height one. Substantive credit goes to the first-abundance specialist for the two-row target gap and infinite construction. The director derived the two marked core coins and the stronger single-deficient-direction statement; the specialist independently audited the strengthening.
