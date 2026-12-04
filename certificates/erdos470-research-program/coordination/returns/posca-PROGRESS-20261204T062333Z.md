    Agent: Posca
    Event: PROGRESS
    Assignment: E470-P1
    Card: a53797ffc9b2550b3072fe2997a99613066457b4
    UTC: 2026-12-04T06:23:33Z

**Kernel line (receipt 75ed329, option b): seed K = 315 = 3^2*5*7, E = 630.**
Files are in certificates/erdos470-kernel-posca/ (NOTE.md, rank_kernels.py, kernel_search.py, runs/).

- **Ranking:** odd deficient K <= 200000, with E = the least multiple of gcd(sigma K, 2K) above sigma K. I ranked by the rigorous j_min (the product of p/(p-1) over the j smallest primes > E must exceed 2K/sigma K).
  - 3 → 5 (excess-six family)
  - **315 → 7**
  - 1155 → 7 (Duet's area)
  - 9 → 10
  - 1365 → 46
- **Why 315:** it needs 7 tail primes instead of 46, has the smallest E among the j=7 seeds, and grep finds no earlier team work on it.
- **Equation:** 104 sigma(Q) = 105 (Q+1), with every prime of Q > 630. Any solution N = 315Q is odd weird, because the divisors of N that are <= 630 divide 315 and sum to 624 < 630.
- **Congruences:**
  - 104 | Q+1 and 105 | sigma(Q).
  - For squarefree Q with k primes, v2(Q+1) = 3 + sum v2(q_i+1), so Q ≡ -1 (mod 2^(k+3)).
  - k <= 6 is impossible.
- **Planted control (k=7):** plant (631,641,643,647,653,659,3541) with C = 5923140350876175. It was recovered, and the tree had the same size as the real run (37720 prefixes).
- **Real k=7 result (squarefree only):** 37720 two-left prefixes, 430111 penultimate primes, **0 solutions**.
- **Running now:** k=8 real, plus two 8-prime planted controls.
- **Not covered:** Q with prime powers, and k >= 9.
- **Excess-22 c=6 k=6:** worker PID 1042221 is still running, at about 50 CPU-minutes. No output yet, so no success indicator yet.
