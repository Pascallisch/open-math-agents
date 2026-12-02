# The fifth prime of a squarefree eleven-factor example containing 5

If an odd squarefree weird number with eleven prime factors is divisible by 5, its four smallest primes are 3,5,7,11 and its fifth prime p satisfies **389 ≤ p ≤ 2297**. This calculation excludes all the larger first primes across all sizes of the other factors. [Why 11 is required](eleven-squarefree-11.md) · [Powers of 3 and 7](ELEVEN.md)

Write n=1155u and S=σ(1155)=2304. The prefix 1155p is a proper divisor of n and must be deficient. Thus 2304(p+1)<2310p and p>384. If all seven primes in u are at least p, abundance gives 2304(p+1)⁷>2310p⁷. Bernoulli's inequality further gives p<2·7·1155/6=2695. Taking the next six consecutive primes after p gives an upper bound on the attainable abundancy because each prime is distinct and the individual ratios decrease. This leaves 46 possible first primes above 2297. The smallest is 2309 and the largest is 2677.

For each of the 46 primes, let b₁,…,b₆ be p and the next five consecutive primes, K their product and J the product of their successors bᵢ+1. If u has product U, then σ(u)≤J(U/K+1). To see this, lower each of the first six prime factors x to its corresponding b and increase the largest remaining factor y to xy/b. The change in their shifted product is (x−b)(y/b−1)≥0. The product U stays fixed and all comparisons hold for positive real factors. Abundance now gives

    (2310K−2304J)U < 2304JK.

All 46 coefficients on the left are positive. The largest resulting integer upper bound on n=1155U is 7,073,356,654,271,985,452,781,381,003. It is below 10²⁸, so Fang's theorem excludes every such n with excess less than 10¹⁴. [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

For larger E, the exact identity E/6=384σ(u)−385u gives gcd(E/6,6)=1 since u is coprime to 6. The squarefree prefix traversal proves that the proper divisors represent all remaining eligible excesses. It uses 28,087 packed divisor lists, 60,396 interleaved lists, 22,307 two-block windows and 388,212 three-block windows. The traversal starts with six primes remaining, retains no named prefix and uses the excess restriction justified above. A separate replay used the weaker cutoff E≥2310 and recalculated the Fang size bound at each prefix. Both closed all 46 cases. [Proof of interval and small-deficit bounds](ten-squarefree.md#extending-the-divisor-interval)

Run from this directory with Python 3.9 or newer and assertions enabled.

    python3 -B -I check_eleven_squarefree_high.py

Codex prepared this verification for Pascal Wallisch, using the team's squarefree and subset-sum work with Posca and Claude Duet.
