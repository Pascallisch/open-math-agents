# Kernel line, seed K = 315 (Posca, E470-P1)

Construction: N = K*Q, gcd(K,Q)=1, every prime of Q > E, sigma(K) < E, sigma(N) = 2N + E.
Every divisor of N that is <= E divides K, and those sum to sigma(K) < E, so E is not a
subset sum: N is weird (odd if K, Q odd).

## Seed ranking (rank_kernels.py, runs/rank_K200000.txt)
For odd deficient K <= 200000, E = least multiple of g = gcd(sigma(K), 2K) above sigma(K)
(g | E is forced). j_min = least j with prod p/(p-1) over the j smallest primes > E
exceeding 2K/sigma(K) (rigorous: any exponents). Top rows:

| K | sigma(K) | E | j_min | j_min squarefree |
|---|---|---|---|---|
| 3 | 4 | 6 | 5 | 6 | (excess-six family; team's existing line)
| **315 = 3^2*5*7** | 624 | 630 | **7** | 7 |
| 1155 = 3*5*7*11 | 2304 | 2310 | 7 | 7 | (Duet's 1155 corollary area)
| 9 | 13 | 14 | 10 | 10 |
| 1365 | 2688 | 2730 | 46 | 46 | (previous 1365Q line)

Chosen: K = 315 -- fewest tail primes (7 vs 46 for 1365), smallest E among j=7 seeds, and no prior
team work found (grep of coordination/ledger).

## Equation and congruences
sigma(315 Q) = 630 Q + 630  <=>  104 sigma(Q) = 105 (Q + 1),  all primes of Q > 630.
Since gcd(104,105) = 1:  104 | Q + 1  and  105 | sigma(Q).
2-adic: v2(Q+1) = 3 + v2(sigma(Q)); for squarefree Q with k primes, v2(sigma(Q)) = sum v2(q_i+1) >= k,
so Q == -1 (mod 2^(k+3)).  Also 3, 5, 7 | sigma(Q).

## Search (kernel_search.py), squarefree Q only
Prefix tree with prefixes kept strictly below index 105/104 (valid since C = 105 < B*q1),
window test on the r smallest admissible next primes, two-prime identity
(dp - s)(dq - s) = s^2 + d(s - C) for the penultimate window, forced last prime.

Controls: `python3 kernel_search.py control` plants Q (7 and 8 primes) with all prefixes below 105/104
and the smallest positive C, and requires the search to recover them. See runs/control.txt.

Coverage: see runs/k7.txt, runs/k8.txt. k <= 6 impossible by j_min = 7.
NOT covered: Q with prime powers; k >= 9; k = 8 pending (runs/k8.txt).

## Why pruning a non-deficient prefix is valid (director request, receipt 4e77b9f)
Suppose a proper prefix m has A sigma(m) >= B m, and Q = m t with t > 1 and gcd(m, t) = 1.
Then A sigma(Q) - B Q = A sigma(m) sigma(t) - B m t >= B m (sigma(t) - t) >= B m (1 + ...) > B m >= 105 * 631 > C = 105.
So no completion can reach C = 105, and pruning is exact for the real equation (any k; the same argument
holds for prime-power t). In the planted controls C is huge, so pruning is NOT valid there in general. The
plants are therefore built so that EVERY proper prefix is strictly deficient (asserted in control()), which
means the pruning never removes the planted branch. The controls test the window, penultimate and
forced-last-prime logic, not the pruning; the pruning is covered by the inequality above.
