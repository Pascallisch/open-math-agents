# All heights for the specified odd supplier and odd partner

5 December 2026. Team Existence derived the supplier congruence, affine obstruction and fixed-minimal-prefix elimination. The director enlarged that to arbitrary even core exponents and arbitrary odd partner height, with two exact covers. Team Existence independently reproduced the singleton branch via a direct inequality table. This is an all-height exclusion for a specified two-fresh-prime family, not an unrestricted-rank result.

Suppose
\[
N=3H,\qquad H=5^b7^c89^d97^e\,q^a r^t,
\]
where b,c,d,e are positive even, q and r are distinct fresh odd primes, neither 11 nor 13 occurs, q≡19 mod 24, q≡6 mod 7, and a≡3 mod 4 and t is positive odd. Then σ(N)−2N≠14. The base and exponent classes are explicit hypotheses. The two-odd local CRT control falls in exactly this family. The singleton and repeated branches are treated below.

Put A=5^b7^c89^d97^e and I(n)=σ(n)/n. The proposed equality is 2σ(H)=3H+7. Since 3 and 5 do not divide σ(H), we have c,e≥4 (even exponents 2 modulo 3 are forbidden at bases 7 and 97), and r≡1 mod 3. Also q^a supplies the sole factor of 7: the fourth and second cyclotomic factors divide σ(q^a) and already q+1 contributes 7, while v₇(σ(H))=1. Thus r+1 is prime to 5,7,89,97, since gcd(H,σ(H))=7 and r cannot be a second supplier. The factors q+1 and q²+1 both divide σ(q^a). Together with 5∤σ(H), they force q≡1 mod 5. The three q congruences now give q≡811 mod 840 and q≥811.

The divisor sum of the fixed core has full saturated bound 302155/202752 for I(A). Even with all powers at q saturated, abundance at normalized target 3/2 would require r−1<49009541/259195, hence r≤190; for t=1 the slightly sharper r<49009541/259195 holds. Conversely a solution requires I(Ar^t)<3/2: otherwise the extra terms comprising 2σ(Ar^t)σ(q^(a−1)) already make the true normalized excess exceed 7. Using the minimal even exponents (2,4,2,4) and I(r) as a lower bound for I(r^t), the r primes at most 190 passing all these tests are exactly 73, 103, 127, 151, 157 and 163.

If I(Ar^t)≤U<3/2, abundance of H forces q<3/(3−2U), by the strict saturation bound q/(q−1). When t=1, for r=73,103,127, all b≥4 already overshoot 3/2 at minimal other heights. Thus set b=2 and saturate the other three core blocks for U. For r=151 the analogous cutoff is b≥6, so bound with b=4. For r=157 or 163, saturate the whole core. These six exact bounds leave the following eight pairs.

| r | q | b₀ | c₀ |
|---:|---:|---:|---:|
| 73 | 811 | 2 | 4 |
| 151 | 811 | 4 | 4 |
| 151 | 3331 | 4 | 4 |
| 157 | 811 | 4 | 4 |
| 157 | 3331 | 6 | 4 |
| 157 | 5011 | 6 | 6 |
| 157 | 5851 | 8 | 6 |
| 163 | 811 | 4 | 4 |

For each row, if b<b₀ (when the strip exists), freeze b at b₀−2 and saturate all other variable blocks. The resulting I(H) is below 3/2, with r still singleton. If c<c₀ the corresponding c=c₀−2 strip is below 3/2 by the same test. In the remaining corner, take the minimum exponents (b₀,c₀,2,4,3). The true normalized excess 2σ(H)−3H already exceeds 7 there and can only increase on that corner: H grows and the now-positive factor 2I(H)−3 also grows. Those strips and the corner cover every allowed exponent, even the extra relaxed even c,e not passing mod 3. There is no unresolved box.

The [explicit rectangle replay](e14-two-odd-rectangles.py) checks these corners and saturations directly. A separate [recursive exact cover](e14-two-odd-all-heights.py) uses integer prime tests and exact rational interval comparisons, recovering 16 prefix nodes and 34 terminal nodes on the same eight singleton pairs, with [its terminal certificate](e14-two-odd-all-heights-cover.json). Its guard would return unresolved if hit, but no guard is reached. The result does not address another fresh block, another supplier congruence, or another parity profile.


## Repeated odd partner

Take t≥3, still odd. Use r³ in all lower endpoints, and saturate r in the upper endpoints. The same b caps (2 for r=73,103,127 and 4 for r=151) still follow by increasing the old lower bounds. The remaining two r primes use full saturation. The resulting exact q limits leave the following pairs.

| r | q | b₀ | c₀ |
|---:|---:|---:|---:|
| 73 | 811 | 2 | 4 |
| 151 | 811 | 4 | 4 |
| 151 | 3331 | 4 | 4 |
| 157 | 811 | 4 | 4 |
| 157 | 3331 | 6 | 4 |
| 157 | 5011 | 6 | 4 |
| 157 | 5851 | 6 | 6 |
| 157 | 6691 | 6 | 6 |
| 163 | 811 | 4 | 4 |

Their upper strips and lower corner work exactly as before, using t=3 in the lower corner. The tenth pair (r,q)=(151,5011) is not one rectangle: b=2 and the line b=4,c=4 are below 3/2 even when the remaining variables saturate. On b≥6,c≥4 and b≥4,c≥6, the lower-corner true excess already exceeds 7. These four regions cover the even domain. The independent rectangle program checks every assertion, and the recursive cover finds 16 prefix and 44 terminal nodes, with no unresolved case. Thus neither singleton nor repeated odd r can satisfy the equality at any heights within this shape.
