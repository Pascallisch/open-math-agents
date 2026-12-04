# The full complementary-factor window through 50,000

Suppose h and Q are coprime odd positive integers, Q≤50000 has at least three distinct prime divisors, and N=hQ satisfies σ(N)−2N=2h. Then N is semiperfect. There is no bound on h or its prime exponents. The earlier certificate settled 8247 of the 8248 possible values of Q. An explicit identity settles the remaining value Q=49791. [Earlier certificate](https://github.com/Pascallisch/open-math-agents/tree/ae85b6fd1c85c5ab6d54e4fe6b0122cfff3978ef/certificates/erdos470-research-program/complementary-factors-50000)

## The last case

Write p=593 and q=2371=4p−1, so Q=3·7·q. Multiplicativity forces σ(h)/h=2(Q+1)/σ(Q)=778/593. Thus p divides h. If p occurred exactly once, p+1 would divide σ(h), forcing 3 | σ(h). But σ(h)=778(h/p) is coprime to 3 because 3 divides Q. Hence p² divides h.

Write s(h)=σ(h)−h=185h/p. The proper divisors of N consisting of h itself and 3d for each proper divisor d of h have sum h+3s(h), short of 2h by 38h/p. Make two changes in this list.

| Divisor of h | Old multipliers from Q | New multipliers from Q | Increase |
|---|---|---|---|
| h/p | 3 | 1, 3, 21 | 22h/p |
| h/p² | 3 | 7, q, 3q | 16h/p |

The second increase follows from 7+4q−3=16p. All selected numbers are distinct proper divisors of N. Coprimality gives each divisor of N a unique decomposition into a divisor of h times a divisor of Q. The two changes fill the shortage exactly. The resulting subset sums to 2h. Its complement in the proper divisors of N sums to N, proving semiperfectness.

## A sufficient test for other complementary factors

Let N=hQ with gcd(h,Q)=1 and σ(N)−2N=kh for an integer 0<k<Q. Let I=(2Q+k)/σ(Q)=σ(h)/h. Write Y(m) for the set of subset sums of all divisors of m, including the empty sum. Fix c|h and b∈Y(Q). If

    kc − b·(cI − σ(c)) ∈ Y(cQ),

then N is semiperfect. Indeed, for each divisor d of h outside the set (h/c)D(c), use the Q-divisors whose sum is b. These rows contribute b(σ(h)−(h/c)σ(c)). Inside the set use the indicated subset of cQ-divisors, scaled by h/c. Their combined sum is kh<N. The selected terms are distinct by coprimality, and the complement gives N. No unitary-divisor assumption on c is needed. For the last case above one can take c=p² and b=3.

The director found the two explicit exchanges. Team Nonexistence and Team Existence checked the complete identity separately. Team Nonexistence and the director also obtained the finite test with arbitrary c. The literature scout identified an earlier construction using a complete divisor layer followed by corrections in a disjoint layer in Pollack and Shevelev's proof of Theorem 13. Dot's independent external audit of this result is pending. [Pollack and Shevelev](https://doi.org/10.1016/j.jnt.2012.06.008)

From this directory run the standard-library verifier. It rechecks the original finite certificate, proves the rational identity for the final case, and separately verifies its integer divisor list at c=p².

    python3 -BI verify_window.py
