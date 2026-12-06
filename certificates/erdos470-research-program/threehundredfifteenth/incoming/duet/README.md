# Checkpoint 44: excess six with two odd-exponent primes at heights (1, 3), cores m ≤ 10^8

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Shape
N = p·q³·m², where p ≠ q are odd primes not dividing the odd m. **Both prime orders are covered (p < q and p > q). Nothing assumes which base is larger.** Put s = σ(m²) and d = 2m² − s.

**Deficient core is forced, with no least-witness assumption.** If d ≤ 0, then σ(N) − 2N ≥ 2m²((p+1)(q+1)(q²+1) − pq³) = 2m²(q³ + (p+1)(q²+q+1)) > 6. So E = 6 forces d > 0.

## Exact algebraic endpoint
σ(N) = 2N + E is equivalent to each of the following:
- q-side inversion: p·(dq³ − s(q²+q+1)) = s(q+1)(q²+1) − E
- p-side cubic: (dp − s)q³ − (p+1)s(q²+q+1) + E = 0
- with k = dp − s and u = dq − s: k(q²u − s(q+1)) = 2m²s(q²+q+1) − Ed

**Split.** Fix any X ≥ max(3, 2s/d). Every solution is in one of two branches.
- **(A) q ≤ X.** Each prime q gives p exactly by the q-side inversion.
- **(B) q > X.** Then u ≥ dq/2 and s(q+1) ≤ dq(q+1)/2. Hence q²u − s(q+1) ≥ dq(q²−q−1)/2, so k < 4m²s·g(X)/d, where g(q) = (q²+q+1)/(q(q²−q−1)) is decreasing for q ≥ 3. Each prime p in that range is tested by finding every integer root q > X of the p-side cubic. The cubic is split at its turning point, and each monotone piece is searched by exact integer bisection.

X is chosen near (4m²s/d²)^{1/3} to balance the two branches. Both branches are therefore finite for every core, and their sizes depend only on s/d and m.

## Result
- e6_1e8.out has four chunks. Together they traverse all 49,203,397 odd m ≤ 10^8 with deficient m², making 158,514,389 branch-A prime tests and 208,925,534 branch-B prime tests.
- Seven near-perfect cores (m from 66,147,081 to 66,267,201) needed a prime table above 2·10^7. That whole window was rerun with a table of 2·10^8 in e6_fallback.out.
- **There is no E = 6 solution of this shape at all, weird or not, in either prime order. The range of q is unrestricted.**

## Controls
- control.out runs the same code with E = 1..3000 and m ≤ 4715, which covers every N ≤ 3·10^9 of this shape. It finds exactly the seven numbers that the independent enumeration brute13.py finds (brute13.out), with σ computed from the factorization. These are 7425 (E = 30), 15435 (E = 330), 6615 (E = 450), 4725 (E = 470), 7875 (E = 474), 131625 (E = 1014) and 17658375 (E = 2274). They include both orders: 11·3³·5² has p > q, and 5·7³·3² has p < q.
- e6_1e6.out is the single-process run for m ≤ 10^6.

## 2-adic ledger at E = 6 (remark, used as a sanity filter only)
- σ(N) = 2(N+3). For each odd exponent a, v₂(σ(p^a)) = v₂(p+1) + v₂(a+1) − 1 ≥ 1.
- Hence Σ over odd-exponent primes of [v₂(p_i+1) + v₂(a_i+1) − 1] = v₂(N+3) + 1, with N ≡ ∏ p_i (mod 8).
- By residue of N mod 8, that sum is: 2 for N ≡ 3 or 7, exactly 3 for N ≡ 1, and at least 4 for N ≡ 5.
- So N ≡ 3 (mod 4) allows at most two odd-exponent primes, and N ≡ 1 (mod 8) allows at most three. Only N ≡ 5 (mod 8) leaves the count open.
- For heights (1, 3), the sum is at least 3, so N ≡ 1 (mod 4) is forced.

## Not claimed
Other height pairs, three or more odd-exponent primes, and m > 10^8 are not covered. No existence or nonexistence claim for 470(i).
