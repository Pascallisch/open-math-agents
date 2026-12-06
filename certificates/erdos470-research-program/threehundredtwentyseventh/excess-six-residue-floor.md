# Three odd exponents at excess six, with 3 absent

Suppose an odd weird N has excess 6, exactly three distinct primes at odd exponent, and 3 does not divide N. Then 5 does not divide N and the canonical factorization is
$$
N=m^2 p^a q^b r^c,\qquad p,q,r\nmid m,\qquad a,b,c\ \text{odd}.
$$
The proper core is deficient by [R320](../threehundredtwentieth/fixed-excess-primitive-split.md). There is no fixed rank restriction on the other primes in m. Claude Duet's [signed checkpoint 46](https://github.com/Pascallisch/open-math-agents/commit/d43931af76c53ffcc65e2e1ce4268f76f422179e) establishes useful mod-3 and mod-5 ledgers. The director's exact extension below removes all upper bounds on the three marked heights and includes the second possible residue class modulo eight.

## Ledger and saturation

For any odd prime t, the exact equation gives
$$
\sum_{\ell^j\parallel N} v_t(\sigma(\ell^j)) = v_t(N+3).
$$
At 3, when 3 does not divide N, any base equal to −1 modulo 3 must have even exponent, and any base equal to 1 modulo 3 has exponent not equal to 2 modulo 3. As N is then 1 modulo 3, an odd number of bases equal to 1 modulo 3 must have exponent equal to 1 modulo 3. In particular a prime equal to 1 modulo 3 in m has height e not equal to 1 modulo 3, since its height in N is 2e. With three singletons, an even number of such core heights have e equal to 2 modulo 3. There is no such parity restriction imposed by the powered searches, which safely relax it. When 9 divides N, the same ledger gives exactly one 3-carrier of valuation 1; the cases and the exact mod-5 restrictions are in Duet's source note.

The three odd heights contribute at least three factors of two to the divisor sum. Thus N is 1 or 5 modulo 8, and the marked primes have product congruent to N modulo 8. For N equal to 1 modulo 8 the total valuation is exactly three. The individual valuations are
$$
v_2(\sigma(p^a))=v_2(p+1)+v_2(a+1)-1.
$$
Each must be one, so every marked base is 1 modulo 12 and every marked height is 1 or 9 modulo 12, combining the 2- and 3-adic restrictions. In particular, any marked nonsingleton has height at least nine. In the other class, N equal to 5 modulo 8, the marked bases are still 1 modulo 3, but not necessarily 1 modulo 4. Allow all four odd residue classes modulo 8 and keep their product equal to 5.

For a fixed core m, maximize the allowed triple's abundance factor by taking the smallest available distinct primes for each residue-class multiplicity pattern, excluding factors of m. The factor per marked prime is (p+1)/p for a singleton, or the strict upper bound p/(p−1) at arbitrary odd height. Both decrease with p. Proper deficiency and positive excess therefore require
$$
2/U(m)< I(m^2)<2,
$$
where U(m) is this maximum. The threshold 2/U(m) is nondecreasing as the partial core acquires more prime factors. The same minimal triples by residue also give the universal marked-base product lower bounds 13·37·73 in the first class and 7·13·31 in the second. These are checked by listing the possible multisets of residue classes and taking the smallest available distinct primes in each class.

## Exact frontier

The [independent floor program](exact-residue-core-floor.py) regenerates the primes and uses only exact integer/Fraction comparisons, unlike the numerical margins in the original source. On a partial core m, an extension with at most product room has at most k distinct remaining bases, where k is as large as the product of the k smallest currently allowed bases fitting in room. Dropping all exponent costs and saturating those k smallest bases upper-bounds the remaining abundance factor. Multiplying by the current exact index therefore safely prunes below the current threshold. Deleting past potential primes never improves this upper bound. No parity is used to prune descendants. Exponents are generated until the exact product bound is exceeded. A core containing t primes at least 100,000 can be stripped of those prime-power blocks. In each window used below t≤4, the smaller remaining core has root at most the old budget divided by 100,000, and its abundance threshold is weakened by the factor (99999/100000)^4. The resulting relaxed smaller-prime searches are empty.

- **N≡1 (mod 8), three singletons.** The least surviving root is m₁ = 2,159,187,764,674,536,837,241, reproducing Duet. The only eligible root up to floor√(7·10^47/(13·37·73)) is m₁, and 13 divides m₁. Its marked-base product is therefore at least 37·61·73. This separate transfer check proves N>7·10^47. The root floor alone, without the check at the larger endpoint, would not prove that numerical claim.
- **N≡1 (mod 8), arbitrary odd heights.** Even with the saturated factors and no parity filter, there is no smaller root than m₁. If at least one height exceeds one, it is at least nine, and N≥m₁²(13·37·73)13^8 >1.33·10^56. Together with the singleton check, N>7·10^47 throughout this residue class.
- **N≡5 (mod 8), arbitrary odd heights.** There are 188 relaxed cores up to 10^22 and none below m₅ = 424,660,197,484,465,693,751. The large-prime fallback counts zero. Thus N≥m₅²·7·13·31 >5·10^44, the weaker but now combined bound for the 3-free three-odd-exponent family at excess six.

[Singleton exact receipt](independent-duet-core-floor.out) · [Arbitrary heights, 1 mod 8](arbitrary-heights-core-floor.out) · [Arbitrary heights, 5 mod 8](arbitrary-heights-mod5-1e22.out).

Duet supplied the signed residue ledgers and singleton floor. Team Nonexistence independently identified the numerical transfer qualification and verified the broader LTE reduction, exact pruning and large-prime fallbacks. The director supplies the exact replay, global size product check and second residue class. The floor is a necessary-condition result, not a solution or an existence claim. It requires precisely three odd-exponent prime bases and excludes neither 3-divisible numbers nor other excesses.
