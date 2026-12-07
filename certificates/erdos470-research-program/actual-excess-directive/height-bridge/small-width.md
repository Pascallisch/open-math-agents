# Director's audit of the first bounded-offset intersection

Nonexistence I's bounded-offset expansion gives the lowest permissible limiting value six for E²/(DN) for same-residue exterior singleton triples, with j=3 and sum of offsets zero. Nonexistence II supplied the following constructive exclusion. The director separately checked the identity by polynomial expansion and the cap inequalities below. The audit here concerns bounded offsets, not an independent verification of the larger uniform variable-width cone in the lead's manuscript. External referee review is pending.

Suppose the deficient unitary core has D=2K−σ(K) dividing K, S=σ(K)/D=2K/D−1, and all multiples of D from 0 to D S attainable by full K-divisors. Let p<u<z be fresh odd primes in one nonzero residue d modulo 3. Assume they are 3S plus bounded offsets, with S growing, and their product with K is abundant. Set A=(u−p)/3, B=(z−u)/3 and x=S−(p−d)/3. The integers A,B are positive even. If X=p+u+z−9S, the exact expansion has leading coefficient 9−3X and bounded lower-order terms after rescaling. X is a multiple of six. Positivity implies X≤0 for large S. Thus 3x−2A−B=d−X/3≥d. Each parameter A,B,x stays bounded.

Set n=max(0,A+B+d−2−x,ceil((A+d+(d−1)B−x)/(3B))) and m=max(0,A+n−x). For row weights 1,p,u,z,pu,pz,uz take the seven digits
$$
\big(d(2A+B),\ S-x+A+d+(d-1)B-3Bn,\ S-x+d(A+B)-3(A+B),\
S-x-3Am,\ S-x+A+B+d-2-n,\ S-x+A+n-m,\ S-x+1+m\big).
$$
Their weighted sum is exactly puz, as the symbolic replay checks for both values of d. Each digit is nonnegative for sufficiently large S since the offsets are bounded. To check the upper caps, put v=2x−A. From 3x≥2A+B+d obtain v≥(A+2B)/3≥2. The bound n+1≤v follows termwise: for the second argument of the maximum use 3x≥2A+B+d−1; for the ceiling use A+d+(d−1)B−x≤v+2≤3B(v−1). This also gives m+1≤x. The remaining singleton and mixed coefficients are at most S directly from the definitions of n,m and x≥0. The unit coefficient is bounded. Thus the seven disjoint K-rows represent Dpuz. Their complement among the lower rows represents the actual E. This removes the bounded-offset same-residue case under the indicated core coverage hypothesis, including j=3. No infinitude of prime triples or such cores is assumed. [Symbolic replay](check-digits.py)
