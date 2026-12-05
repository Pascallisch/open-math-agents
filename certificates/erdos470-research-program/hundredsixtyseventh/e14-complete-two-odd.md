# Excess 14 is impossible on the exact square-core/two-fresh-odd profile

5 December. Team Existence closed the complementary supplier branch by a deliberately wider cover. The director independently reproduced it with tighter residue checks. Team Nonexistence checked the scope reduction, the small-prime branch and independent support bounds.

Let
\[
N=3\cdot5^b7^c89^d97^e\,q^a r^t
\]
where b,c,d,e are positive even, q and r are distinct fresh odd primes with neither 11 nor 13 present, and a,t are positive odd. Then σ(N)−2N≠14. All six exponent heights are unrestricted. Additional fresh bases or a different core or parity pattern are not included.

Write H=N/3 and A=5^b7^c89^d97^e. A putative equation is 2σ(H)−3H=7, so gcd(H,σ(H))=7 and v₇(σ(H))=1. No fixed core block can supply 7: at 7 the sum is 1 modulo 7, and 5 and 89 have order 6 while 97 has order 2. Their successor lengths are odd. Thus there is one actual exterior supplier, name it q. Since q and r have odd exponents and 3∤σ(H), both q and r are 1 mod 3, and q is 1 or −1 mod 7 by its divisor-sum order. The case a≡3 mod4 is [already closed without further q congruence restrictions](../hundredsixtysixth/e14-all-dyadic-supplier-orders.md). Remain a≡1 mod4.

If q≡1 mod7, 7|(a+1) forces a≡13 mod28. If q≡−1 mod7, v₇(q+1)=1 since q+1 divides its divisor sum and we have only one available 7. We keep every a≡1 mod4 in that second branch, relaxing any additional constraints. Also q≠4 mod5 because otherwise q+1 would contribute the input 5. As before H≡3 mod8 by nonsquareness and the exact equation, and A is square, so r≡3q mod8.

## The two small primes

The necessary q constraints leave only 43 and 127 below 181 (11,13 and the input primes are already excluded). Both are 1 mod7, so a≥13. At q=43 the minimal allowed core times q^13 already has normalized excess exceeding 7, and all increases and the additional partner only increase it. At q=127 the same test with b=4 excludes b≥4, forcing b=2. Saturating the other blocks yields an index upper bound U below 3/2, and hence requires r<3/(3−2U)=34214400/226279. The minimum Ar test, primality, freshness and r+1 output restrictions leave the relaxed r list {73,103,151}. Their residues modulo 8 are 1,7,7, whereas q=127 requires r≡5 mod8. This excludes q=127 without an exponent cutoff.

## Larger q and independent replays

For q≥181 saturation of A and q gives M=(302155/202752)(181/180)<3/2. The necessary inequality r<1+M/(3/2−M)=10948608/10597 and the lower deficient-prefix check leave exactly 44 partner primes. For each distinguish t=1 and all odd t≥3. Bound I(Ar^t) on every deficient box by U<3/2, then use q<3/(3−2U) and retain the necessary input/output conditions. The resulting 64 distinct q primes give 163 pair/height cases after applying r≡3q mod8. Exact monotone saturation below 3/2 or an actual minimum normalized excess exceeding 7 closes every terminal box. The explicit replay traverses 108 prefix and 715 terminal nodes, no unresolved box. The exponent stride is 28 for the order-one supplier, 4 for the order-two supplier, and 2 on variable odd t and even core axes.

The separate Team Existence replay uses a wider q and r cover without the generic mod8 filter. Its 116-prime pool gives 648 pair/height cases and 2808 terminal nodes, all closed. This independent count is larger because it deliberately retains additional candidates, not because it finds a disagreement. Use [Team Existence's proof](e14-a1mod4-two-odd.md) and [exact replay](e14-a1mod4-two-odd.py), or the [director producer and certificate](e14-a1-director.py).

With both odd a classes closed, no E14 equality in the stated profile exists. The CRT-compatible constructed control from the earlier packet remains deficient, not an exact equality. No inference is made about all odd weird numbers.
