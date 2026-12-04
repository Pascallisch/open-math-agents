# Three ternary divisor rays at coefficients 1, 5, b

Let b be a positive odd integer coprime to 3, distinct from 1 and 5. Put j=1+max(v₃(b−4),v₃(b+4)), M=3^j. For any t≥j all integers

    b(M−1)/2 ≤ n ≤ 3^t

can be expressed by distinct terms from r3^i, r∈{1,5,b}, 0≤i<t. In particular the infinite three-ray set has a conductor at most b(3^j−1)/2 (choosing a sufficient height for each target). The loss can be bounded quadratically in b, since M≤3(b+4). The fixed-height result applies to the excess of an odd N divisible by 3^{t−1} whose 3-free part has divisors 5 and b; if n<N, every term is a proper divisor of N. Distinct 3-free coefficients ensure disjoint terms. The proof uses no additive density estimates.

At each index the 1,5 rows give a digit d∈{0,1,5,6}. To match an ordinary ternary target digit r from carry c, all new carries are (c+d−r)/3 with r≡c+d modulo 3. Encode a carry subset by its binary mask. Starting at 1, the transition rows for digits 0,1,2 respectively are

| Mask | 0 | 1 | 2 |
| --- | --- | --- | --- |
| 1 | 5 | 1 | 2 |
| 2 | 4 | 5 | 1 |
| 4 | 2 | 4 | 5 |
| 5 | 7 | 5 | 7 |
| 7 | 7 | 5 | 7 |

A final mask containing 0 as a carry accepts the integer. Masks 5 and 7 have this property permanently. In particular every multiple of 3 below 3^t is accepted by the 1,5 rows already. For t≥2, 3^t is also represented by the digit 6 at level t−2 and digit 1 at level t−1.

Write C_j for the residues ∑ε_i3^i (i<j), ε_i∈{0,1}. The low target words still in a singleton state after j digits are exactly the set

    U_j=(M−1)/2+4C_j   modulo M.

Indeed in any singleton state a unique digit gives each of the two target residues for which d∈{1,5}. The other residue allows both 0 and 6 and enters a permanent accepting state. Consequently every length-j word on digits 1 and 5 generates its own low residue with singleton terminal, one-to-one at each step. This proves the formula and |U_j|=2^j.

The third ray provides corrections bC_j at the bottom j levels. If all corrections failed to reach a permanently accepting state for target n, their residues n−bC_j would be contained in U_j, hence equal to U_j because b is a unit modulo M. In the ring Z/M, counting with the uniform weights 2^{-j}, C_j has variance (1/4)∑_{i<j}9^i, a unit modulo 3. Variance is invariant under translation and scales by the square of multiplication. Equality of the sets would imply b²≡16 mod M. Since gcd(b−4,b+4) divides 8, this forces b≡4 or −4 mod M, contrary to the choice of j.

Choose a correction y≤b(M−1)/2 from the successful residue. Then 0≤n−y<3^t for n<3^t, and the permanent states accept its remaining higher digits. The endpoint n=3^t was handled explicitly. The hypotheses force j≥2 since b≡±1 and 4≡1 modulo 3. Thus the endpoint proof always has its two needed positions.

The director originated the five-mask analysis and the four-ray quantitative application. Team Nonexistence identified the permanent accepting residue, singleton Cantor boundary and modular variance obstruction, giving the three-ray theorem. The literature scout's separate Kenyon argument had proved eventual coverage for four arbitrary rays; his general safe-cylinder transfer gives coefficient-linear growth in b+c for fixed first pair. The statement above requires just one additional ray and fixes the first pair to 1,5. [Arithmetic verification](check_ternary_three_rays.py) · [Receipt](ternary-three-rays.txt)
