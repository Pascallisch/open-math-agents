# Square V congruence in the late-failure shell

Independent check of the director's seed congruence. Let C=906465 and W=CV with gcd(C,V)=1. Here σ(C)=1693440, 2C=210·8633 and σ(C)=210·8064. Thus

    D(W)/210 = 8633V−8064σ(V) =: k.

In the late-failure setting every prime factor of V is at least 393401, so V is odd and coprime to 8064=2⁷·3²·7. The formula makes k odd; in particular D=420 (k=2) is impossible. If D=210, then k=1 and

    V≡8633⁻¹≡5513 (mod 8064),

so V≡9 mod128, 5 mod9, 4 mod7 and 2 mod3. V is not a square. In particular, an odd number of its prime bases congruent to 2 mod3 have odd exponent.

If V is a square, its unit square residues modulo 168 are 1,25,121. Since 8633≡65 mod168, the exact consequences are:

| V mod168 | k mod168 | minimum positive D | minimum far-tail count |
|---:|---:|---:|---:|
| 1 | 65 | 13650 | 3413 |
| 25 | 113 | 23730 | 5933 |
| 121 | 137 | 28770 | 7193 |

The last column uses the already established strict first-failure bound t>D(W−D−183)/(4W), W≥W₀=140289176831443395, and D/W≤1−s(C)/C. Its right side increases with W and, throughout the permitted D range, with D. The minima therefore follow by exact comparison at W₀ and the listed minimum D; they are necessary counts, not existence statements. All such far primes exceed 60898145508610371 as in the earlier first-failure theorem.

Run `square_v_seed_congruence_audit.py` for integer verification of the coefficients, modular square classes, inverses, monotonicity inequalities, counts and threshold. This does not resolve non-square V or an unrestricted odd-weird search.
