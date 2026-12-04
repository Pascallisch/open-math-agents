# Two singleton primes and the square-cofactor exception

This corrects the singleton companion in the previous nearby-primes report. Its inference T|Auv+1 from σ(A)T=2(Auv+1) requires σ(A) even. It is valid for nonsquare A. The correction does not alter the two-squared-prime theorem or any of its 4,890 numerical tests, where T is odd.

Put N=Auv odd with u<v prime, gcd(A,uv)=1, d=v−u, T=(u+1)(v+1), m=u+v, M=d²−1, and assume σ(N)=2N+2. The polynomial identity T(m−1)−uv(m+3)=M gives the integer j satisfying

    2MA=jT+2(m+3),           Mσ(A)=juv+2(m−1).

To see integrality, multiply the second unknown's defining expression by T and use σ(A)T=2(Auv+1), or reduce 2MA−2(m+3) modulo T. Since 2(m+3)<T for distinct odd primes u≥3, j cannot be negative. If it were zero, then M(2A−σ(A))=8, impossible for even d≥2. So j≥1. Its parity equals that of σ(A), hence j is odd exactly when A is a square.

For twins u>3, u≡2 modulo three yields j≡1 modulo three from the second identity. All j≥4 give A≥[2T+m+3]/3>2u²/3. This holds for every nonsquare cofactor. Universally A≥[T+2(m+3)]/6>u²/6. The sole potentially smaller case j=1 was omitted from the earlier proof. It forces

    u=3s−4,      v=3s−2,      A=y²,      3s²−2y²=1,
    σ(y²)=2y²−2s−1.

Consequently r|y implies r≡1 or 11 modulo 12, by quadratic reciprocity applied to (3/r)=1. Neither 2 nor 3 divides y. The y=1 solution would have u=−1, so y≥11. Also σ(y²)/y²>2−3/y since s≤y and y>1. The saturation of the first three allowed primes 11,13,23 is 299/240, less than 2−3/11. Thus y has at least four distinct primes and y≥11·13·23·37=121693. For any choice of 794 or fewer allowed primes the saturated abundancy is at most the product of r/(r−1) over the smallest 794. This is strictly below 2−3/121693 by exact integer multiplication. The 795th allowed prime is 13513. Therefore y has at least 795 distinct prime divisors, N has at least 797, and N has at least **11,584 decimal digits**. Indeed u=√(6y²+3)−4>2y here, and 4 times the fourth power of the product of the smallest 795 allowed primes already has 11,584 digits. This concerns only the exceptional twin-prime phase j=1 of excess two.

More generally an odd j forces A=y² and

    (2j(u+1)+jd+4)²−8j(d²−1)y²=d²j²−8j+16.

At each prime r|y the right side must be a square modulo r. This supplies residue-class constraints even away from twin primes.

The director identified the missing parity and derived the splitting restriction. Team Nonexistence and the literature scout independently checked the twin phases. Team Nonexistence independently reproduced the 795-prime and digit thresholds with trial division. [Exact arithmetic replay](check.py) · [Output](check.txt). Dot's review remains pending.
