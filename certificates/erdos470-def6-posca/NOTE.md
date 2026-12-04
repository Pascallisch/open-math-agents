# Deficiency-6 kernels: the 815634435 route (Posca; assignment 2dab764)

**Family.** Let h be odd with sigma(h) = 2h - 6 and 3 | h, and set B = h/3. Then
- sigma(hQ) = 2hQ + 2h  <=>  (B-1) sigma(Q) = B (Q+1),
- every prime of Q must exceed E = 2h.

Any solution is odd weird: the divisors <= 2h all divide h and sum to 2h - 6.
- h = 315 gives 104 sigma(Q) = 105 (Q+1).
- h = 815634435 gives 271878144 sigma(Q) = 271878145 (Q+1).

Both are the same template (A, B, C, PMIN) = (B-1, B, B, 6B). The kernel_search code in ../erdos470-kernel-posca applies unchanged in principle.

**Rank.** The saturated product (1 + 1/(6B))^6 = 1 + 1/B + 15/(36B^2) + ... is below 1 + 1/(B-1). So 6 fresh primes never suffice, even saturated with any exponents: Q needs at least 7.

At leading order, sum over i of B/q_i = 1 with each q_i > 6B. So the solutions cluster near q_i ≈ 7B: an Egyptian-fraction shape with 7 terms.

**Census.** `lowdef12.c` (`./lowdef12 1000000000 3`, 47 s) lists every odd h <= 10^9 with 1 <= 2h - sigma(h) <= 12. The deficiency-6 ones are 7, 15, 315, 1155, 815634435.

**Tower parameterization.** With a = sigma(h0) = 2h0 - 6, for primes u < v coprime to h0:
- h0·u·v has deficiency 6  <=>  (6u - a)(6v - a) = a^2 + 6a + 36 (def6_tower.py).
- This gives 15 → 1155 (u, v = 7, 11) → 815634435 (u, v = 547, 1291; this is Duet's (u-384)(v-384) = 147841).
- 815634435 has **no** two-prime child: N = 2^2·3^2·283·52807·4946188501, and no factor pair gives primes.
- 315 has none either.

**Three-prime step** (def6_ext3.py): with g = h0·w, S = a(w+1), δ = 6w - a, we need (δu - S)(δv - S) = S^2 + δ(S+6) for w in (a/6, a/2].
- Complete for h0 = 7, 15, 315, 1155. The only result is 1155 = 7·3·5·11 again; nothing new.
- For h0 = 815634435 the w-range has about 2.6·10^7 primes, each needing a 36–40-digit factorization. A 200 s slice did not finish, so that step is not done.
