# E=6 odd-block ledger and core-floor audit

For odd N, σ(N)=2(N+3), so v_tσ(N)=v_t(N+3) for odd t. If 3∤N, prime inputs 2 mod 3 have even exponent and inputs 1 mod 3 cannot have exponent 2 mod 3; N≡1 and σ(N)≡2 mod 3 force an odd number of 1 mod 3 inputs at height 1 mod 3. If 9|N there is exactly one 3-carrier; LTE gives v3(l+1)+v3(a+1) for l≡−1 mod 3 and odd a, and v3(a+1) for l≡1 mod 3. For 5∤N the corresponding noncarrier rules follow from orders 1,2,4 mod 5.

If N≡1 mod 8 and exactly three input heights are odd, v2σ(N)=3 forces each associated prime and height 1 mod 4. With 3∤N, these primes are 1 mod 12 and their heights are 1 or 9 mod 12. Any nonsingleton has height at least 9. The singleton and powered frontiers use (p+1)/p and p/(p−1) respectively for the three marked bases, maximizing over the two allowed mod-8 class combinations; marked bases are coprime to the square core.

The independent Fraction-based frontier in ../threehundredtwentyseventh/exact-residue-core-floor.py uses safe first-power costs and saturated future-prime factors. Its needed(m) is nondecreasing on extension. For height cutoffs below 10^22, at most four core primes are ≥10^5; dropping them and relaxing parity yields the separate (1−10^−5)^4-scaled small-prime test. This audit checks the pruning logic and ledgers, not a second full frontier replay.

The m-floor alone gives only N≥m₀²·13·37·73, not N>7e47. The latter requires the subsequently supplied exact enumeration through floor sqrt(7e47/(13·37·73)) and the matching large-prime fallback; for the sole reported small-prime candidate m₀, 13 divides m₀ and the marked singleton product is ≥37·61·73. The statements are necessary-condition bounds, not existence results.
