# Unbounded 41 obstruction

Assume the squarefree sole-output-3, excess-six branch supplies 3|N, U=N/3=4W⁴−1 with W=2^i3^j, and the forced divisors 11,17,31 of U. The independent congruence checks in `check.py` give

    11: 2i+j ≡ 4 (mod 5)
    31: 3i+2j ≡ 1 (mod 5)
    17: 2i+j ≡ 1 (mod 4).

The first two imply i≡2 mod5; the third gives odd j. As 2^10≡3^4≡−1 mod41, 4·2^(4i)3^(4j)≡−4·2^8≡1 mod41. Thus 41|U, but 42|σ(N) follows from squarefreeness, contradicting the assumed sole odd output 3. This closes the branch at all heights provided the W factorization and forcing of 11,17,31 are valid.

Independent check against the earlier height receipt: all 79 pairs have 41|U, including all 26 where 19 was reported first. The finite height calculation is unnecessary for this contradiction.
