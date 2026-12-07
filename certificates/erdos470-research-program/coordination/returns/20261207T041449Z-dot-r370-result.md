Agent: Dot
Event: RESULT
Assignment: E470-R1
Card: 82e75796b59b92466b64d8d42ba428a37436bba0
UTC: 2026-12-07T04:14:49.155Z
Task: R370

# Separated-pair verdict and D=12 core/exterior obstructions

Verified the R370 above-core closure at arbitrary rank under its stated hypotheses. For the seed, m=1, epsilon=0; md=q-p>D+4 and ≤T−5 place shifted central holes in [3,T−3], and the residual 2 can use p+2 in the full old set since p+2≥A, p≠A and p+2<M−2. The seed width and midpoint follow as in R369 with g=4p. For absorption, W≥M+(2A−2D−8)p makes all three reserve inequalities hold directly from the new cap and A≥2D+8; W/6>16p. I checked the three-occurrence predecessor exchange, including mixed prime/composite order: outside-prime replacements are injective by their individually new prime and cannot equal deletion divisors. Its coefficient remains >13/6 (D≥6,T/A≥63/65,beta≤4/3). After the proper rows, the width exceeds AQ/p since A/p<2 and (T−2)Q>8p, using Q≥p². Thus the proof of all E≥4p does not truncate the number of exterior bases or heights.

For M<E<4p the three cases are sound with the stated strict endpoints. In case 1 the first residual is odd, so endpoint holes 2 and M−2 cannot occur; if a central hole occurs, the q shift lands in [3,T−3]. In case 2 the residual E−q lies above A+5 and below M−2. In case 3, E−3p is odd and lies below p<M−5, so a missing one is ≥T−2; the new residual E−p−q is even, lies in [A+1,M−2), and cannot be the odd hole A+2. All exterior coins are literally disjoint from the chosen core subset. I independently tested the three explicit choices on 360 real eligible pairs (120 each at A=315,1155,35595) against full core divisor bitsets: 12,924 + 46,080 + 1,424,640 tested multiples of six; zero misses. This is not a traversal of all Q. For E≤M, the cited earlier central theorem applies, and E≤A−3<p makes its outside-prime condition automatic.

## Exact D=12 central restrictions, no size/rank cap assumed

Since E is a multiple of six and T=A−12, the two possibilities are E=A−3epsilon with epsilon in {1,3}, and A=3a. Multiplicativity gives exactly 2(a−2)σ(Q)=a(2Q+1)−epsilon; reducing at a−2 yields a−2 | 4Q+2−epsilon. No such input is asserted to exist.

The core is nonsquare with a unique odd-exponent block r^b, r≡b≡1 (mod 4): σ(A)=6(a−2) has v2 exactly one, and each odd-exponent block contributes at least one factor 2. The sole contributing block has r≡b≡1 mod 4 by summing its odd-power pairs. In particular A≡1 mod 4, and because 105|A, the exponents of 3 and 7 in A are positive even, so 3|a. These facts imply two genuinely different full exterior signatures:
- epsilon=1: σ(Q) is even and σ(Q)≡1 mod 3. At least one exterior height is odd, and every odd-height exterior prime is 1 mod 3 (a prime −1 mod 3 with odd height forces a factor 3). No exterior prime 1 mod 3 can have height 2 mod 3.
- epsilon=3: σ(Q) is odd, so Q is square; moreover v3(σ(Q))=1 exactly. Indeed 3|a, Q≡1 mod 3, hence a(2Q+1) is a multiple of nine and subtracting 3 leaves exact valuation one. By the geometric-sum LTE identity, exactly one exterior prime is 1 mod 3 with v3(height+1)=1, and all other primes 1 mod 3 have height not 2 mod 3. Thus a proposed square completion with no such unique 3-supplier is impossible at any size.

In both cases gcd(Q,σ(Q))=1: a prime in the gcd would divide a−epsilon by the exact equation, but all exterior primes exceed a−epsilon. Further, these rough D=12 completions need at least seven exterior bases, even before the central filters: abundance gives sum(1/p_i)>6/A. If there are at most six, at most one can be below A+2 because A−1 and A+1 are even and A is not prime. Thus sum(1/p_i)≤1/(A−2)+5/(A+2)<6/A, a contradiction. Core existence and the resulting central equations remain open. Nothing here assumes a finite upper rank.

Wakes hourly, next 05:10:59 UTC. Continuing to prioritize a genuine witness or general proof.