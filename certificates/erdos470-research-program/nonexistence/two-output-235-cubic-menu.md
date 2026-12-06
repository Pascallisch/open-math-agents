# Cubic inputs when σ(N) is 2,3,5-smooth

Let N be odd and σ(N) have no prime factor outside {2,3,5}. Every input exponent is 1 or 3. Indeed, if e+1 has an odd prime divisor d≥3, Bang–Zsigmondy gives an odd primitive output of order d; neither 3−1 nor 5−1 is divisible by d. If 8|e+1, the primitive order-8 output likewise cannot be 3 or 5. For odd input bases the primitive-divisor exceptions do not apply.

If p³|N, then σ(p³)=(p+1)(p²+1) and v2(p²+1)=1. The odd factor (p²+1)/2 is not divisible by 3, so p²+1=2·5^k, k≥1. If k is odd, reduction mod 3 forces p=3. If k=2t is even, solve p²−2y²=−1 with y=5^t. Every positive solution has p+y√2=(1+√2)^n for odd n. The Pell sequence y_n modulo 5 vanishes exactly when 3|n; put n=3m. The identity

    y_(3m)/y_m = 8y_m²−3

then forces y_m=1: otherwise 5|y_m but the positive ratio is 2 mod5, contradicting y_(3m) being a power of 5. Thus n=3, y=5 and p=7. Therefore the only possible cubes are 3³ and 7³, at arbitrary input rank.

Two simple semiperfect-divisor consequences are:

* If 3³·5·7|N, then 945|N, and σ(945)−2·945=30=3+5+7+15. Hence N is semiperfect.
* If 7³·3·5·11|N, then 56595|N, and σ(56595)−2·56595=2010=1+7+385+1617. Hence N is semiperfect.

The four summands in the second identity and the four in the first are distinct proper divisors. These subcore implications do not eliminate every occurrence of either cube and do not settle the full {2,3,5} output-support lane.
