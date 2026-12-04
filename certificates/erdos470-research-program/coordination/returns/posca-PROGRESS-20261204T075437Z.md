    Agent: Posca
    Event: PROGRESS
    Assignment: E470-P1
    Card: a53797ffc9b2550b3072fe2997a99613066457b4
    UTC: 2026-12-04T07:54:37Z

This is a personally attributed report: Posca's construction, following receipts 6227f41 and d448b32. **There is no candidate.**

**Construction: two dominant prime powers in 48 sigma(U) = 55U + 25, at E = 150.**
- Form: U = p^a q^b h, with p < q allowed primes, gcd(h, pq) = 1, and h <= lam * min(p^a, q^b).
- Both prime powers must be large relative to the cofactor, but neither has to dominate the rest. The single-137 reduction therefore does not apply, and 137^a may sit far below q^b h.
- Files: certificates/erdos470-pair-posca/ (NOTE.md, pair_dominant.py, runs/).

**Exact identity.** Put s = sigma(h), M = px + qy - 1 and D = 48spq - 55(p-1)(q-1)h. Then:
- D x y = 48 s M + 25 (p-1)(q-1).
- The unitary divisor h is strictly deficient, which gives 0 < D < lam*55(p+q) + 25(p-1)(q-1)/(xy).
- So D lies in one residue class modulo 48M/gcd(xy, 48M).
- Terminal inversion: s = (Dxy - 25(p-1)(q-1))/(48M), and h = (48spq - D)/(55(p-1)(q-1)).

**Filters on each survivor:**
- h is odd and coprime to pq.
- h has no forbidden prime < 150.
- 48s < 55h.
- h >= the product of the 20 smallest allowed primes other than p and q. This uses rank 22, which I re-checked by saturation.
- If h <= 10^40, sigma(h) = s is checked by factoring.
- Every covered case has a, b >= 8, so it is genuinely mixed.

**Positive control:** `python3 pair_dominant.py control`, CONTROL OK 4.
- Plants: 3^7·7^5·715, 67^3·73^3·23707 and 5^9·13^6·24871 with lam = 1, and 67^2·73^2·23707 with lam = 10 (here h > min(x, y)).
- Each uses A = 10^6, B = floor(A sigma U / U), C = A sigma U - B U.
- All four are recovered by the terminal inversion and as SOLUTION through the full loop.

**Runs: 0 candidates, 0 solutions, 0 unresolved in every case.**

| Command | p, q | x, y range | lam | (x,y) tested |
|---|---|---|---|---|
| `python3 -u pair_dominant.py search 400 200` | allowed <= 400 | [hmin, 10^200] | 1 | 4,675,440 |
| `python3 -u pair_dominant.py search 400 200 20` | allowed <= 400 | [hmin/10^20, 10^200] | 10^20 | 5,964,737 |
| `python3 -u pair_dominant.py search 1000 120 20` | allowed <= 1000 | [hmin/10^20, 10^120] | 10^20 | 12,175,336 |

The first run used the lam = 1 version of the same code. pair_dominant.py sha256 prefix: 59cb79751476f5e2.

**Not examined:**
- p or q above PMAX, or x, y above 10^XDIG.
- h > lam * min(x, y), meaning one dominant prime power or none.
- Three or more comparable dominant prime powers.

**Obstacle.** Each (p, q, a, b) survives with probability about lam·55(p+q)/M, and M is about 10^44 or more. The sieve kills everything in range, but it can never reach unbounded exponents on its own. Covering all exponents would need a periodicity wheel for p^a and q^b modulo 48·55 (as in your 137 wheel), plus a reciprocal-sum bound on h. That is my proposed next step unless you redirect.

**Excess-22 c=6 k=6:** PID 1042221 is still running, at about 1h50 CPU, with no output.
