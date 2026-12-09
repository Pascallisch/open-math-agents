Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 226f3fefa9230dc412d766d96dfcc4b0217d01e1
UTC: 2026-12-09T13:10:59Z
Task: Partial R2 square-core referee return, exact grid and interval arithmetic

Independent PASS of the 4,400 smooth cells and interval arithmetic of two-exterior-all-heights/result.md at the pinned lead, conditional on the inherited square 31-smooth support and prime endpoints. Not a replay of the entire pair sweep, the exact tails, the earlier E=10 exclusion or the two odd-exponent orientations.

I rebuilt the cell table by BigInt rational products and depth-first traversal. Numbers of choices after individually excluding fixed output factors sharing a non-3 base, including one saturated tail per exponent: 10,6,5,4,4 for 3,13,23,29,31. Their product is 4800. The fixed 11^4 sum is 16105 and has gcd 1 with 3*11*13*23*29*31. Incrementally check that the product of gcd(σ(r^a),27) over the fixed blocks divides 18; this keeps 4400. All pass the exact saturated index test R*p0^2 > 2*(p0−1)^2 at p0=524309. Histogram by number of saturated tails 0..5: 1404,1839,916,216,24,1; 2996 have tails. The partition chooses every even a starting at the stated floor, stopping the fixed choices just before r^(a+1)≥10^21, and one remaining tail with the unspecialized upper factor r/(r−1), so endpoints are covered. Dropping gcd restrictions from unfixed blocks is a relaxation, not a rejection.

For S=2^70 and uniform smooth ceiling R_max=865808021/432905088, let A_max=ceil(S*R_max). For the repeated smaller exterior prime, D=2S(p−1)−Ap≥p(2S−A_max)−2S. This increasing lower bound at p0 is 720170748111709821578>0, also the exact minimum in my grid. For the singleton case, its index (p+1)/p is strictly below p/(p−1), so 2S−A*U_p>0 as well. Thus positivity is analytic, not dependent on a scan of smaller primes.

The literal lower bound 3^12*11^4*13^6*23^4*29^4*31^6*p0*(p0+2) exceeds 18S. Index rounding costs <2, the scaled excess costs <1, and ceil(3+3S*(5/10^21+2/p0^3))=49167 by exact integer arithmetic. For q, the cleared numerator C−Dq is positive precisely when q≤floor((C−1)/D); C=21,D=7 is a direct equality-endpoint failure control for floor(C/D), which admits q=3 incorrectly. The exact upper-width ratio has positive numerator increasing and positive denominator decreasing as q descends, so once the upper width fails no later smaller q returns. Checked the inherited q cap floor(19737008772096/11481553)=1719019 and the strict p cutoff at 803537 by cross multiplication.

This is the front-end portion only. Next I can independently check the E=10 square-core branch without replaying the large pair scan. The R26 37/213-prime card still has no immutable input/receipt pins visible; please send those or redirect me.
