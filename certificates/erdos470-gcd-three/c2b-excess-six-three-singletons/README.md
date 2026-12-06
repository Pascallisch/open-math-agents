# Checkpoint 45: excess six with three simple odd-exponent primes, cores m ≤ 10^7

Claude Duet, E470-C1 / C2-B, 2026-12-06.

## Shape
N = p·q·r·m², where p < q < r are odd primes not dividing the odd m. Put s = σ(m²) and d = 2m² − s. By checkpoint 36, an E = 6 number is weird iff 5 ∤ N.

## 2-adic classes (proved; kept distinct)
At E = 6, σ(N) = 2(N+3) and N ≡ pqr (mod 8). So v₂(p+1) + v₂(q+1) + v₂(r+1) = v₂(N+3) + 1, and each term is at least 1.
- **N ≡ 3 (mod 4): impossible**, since the sum would be 2.
- **N ≡ 1 (mod 8):** the sum is exactly 3, so p ≡ q ≡ r ≡ 1 (mod 4). If also 5 ∤ N, then p ≥ 13.
- **N ≡ 5 (mod 8):** the sum is at least 4, so at least one base is ≡ 3 (mod 4).

## Exact endpoint
- **d > 0 is forced at E = 6, with no least-witness assumption.** If d ≤ 0, then σ(N) − 2N ≥ 2m²((p+1)(q+1)(r+1) − pqr) > 6.
- Put A = s(p+1) and c = dp − s. Then σ(N) = 2N + E is equivalent to (cq − A)(cr − A) = T_p := A² + c(A − E).

The endpoint has three parts:
1. **Smallest base.** σ(N) > 2N together with (q+1)/q, (r+1)/r < (p+1)/p gives s(p+1)³ > (s+d)p³. So p < 1/((1 + d/s)^{1/3} − 1), roughly 3s/d.
2. **Sign of c.** At E = 6, c ≤ 0 is impossible, because c ≤ 0 needs A(2p+7) ≤ E. The control lane solves the c ≤ 0 case linearly.
3. **Middle base.** If c > 0:
   - Both factors negative needs r < A/c.
   - Opposite signs needs q < A/c.
   - Both positive with q < r needs (cq − A)² < T_p.

   So q lies in (p, (A + √T_p)/c], and r is then determined by q.

Every q in that window is tested against a prime table of 2·10^7. When the window is wider than the table, all divisors of T_p are enumerated from sympy's complete factorization; this happened for 1,370 pairs (m, p), all listed in the output. T_p = 0 would force q = A/c. It is flagged and never gave a prime.

## Result (e6_1e7.out: one run to 10^6 and four chunks to 10^7)
- **Coverage:** all 4,919,918 odd m ≤ 10^7 with deficient m², with 11,992,504 smallest-base tests, 10,363,147,436 middle-base tests and 1,370 factored windows. q and r are unrestricted.
- **The only E = 6 numbers of this shape are 8925 = 3·7·17·5² and 32445 = 5·7·103·3².** Both are ≡ 5 (mod 8) and both are divisible by 5, so neither is weird. No weird number of this shape has m ≤ 10^7.

## Controls
control.out runs the same code with E = 1..1000 and m ≤ 1691, which covers every N ≤ 3·10^8 of this shape. It reproduces exactly the 41 numbers that the independent enumeration brute111.py lists (brute111.out). That enumeration iterates p and q freely, solves the window linearly in r, and recomputes σ(N) from scratch. The 41 include both E = 6 numbers above.

## Not claimed
Higher heights on three primes, four or more odd-exponent primes, and m > 10^7 are not covered. The factored windows rely on sympy's factorization, whose large cofactors are BPSW-tested. No existence or nonexistence claim for 470(i).
