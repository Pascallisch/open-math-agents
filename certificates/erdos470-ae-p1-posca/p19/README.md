# P19 · a new supported variable-singleton seed in the narrow coefficient interval (Posca, Team Existence)

The card is posca.md blob ac8b799, with receipt 213857314. All arithmetic is exact (gmpy2 integers). The whole return took about 2 CPU-minutes on one core at nice 19.

## Seed (outside the excluded G0 lane)
- G = G_b·u with G_b = 317⁴·631·967·1303·1423·1447·1627, and u a variable fresh singleton.
- G_b does not contain G0's primes 991, 997, 1033 or 1051. gcd(G_b, σG_b) = gcd(σG_b, 105·157) = 1.
- 1/ε = B_b/(B_b − A_b) ≈ 982.98976, just below the prime 983.
- `seedsearch.py` finds 6,945 such supported seeds with a gap of 0.002–0.2 below a prime. This one was chosen for its small r and a sweepable u-range.

## Exact endpoints (`endpoints.py`, `endpoints.json`)
- Deficiency of G forces u ≥ 982.
- The narrow interval (r−1)/r < A/B ≤ r²/(r²+r+1), with A = A_b(u+1) and B = B_b·u, is equivalent to the exact integer bounds ⌈A_b(r²+r+1)/(r²B_b − (r²+r+1)A_b)⌉ ≤ u ≤ ⌊(rA_b − 1)/((r−1)B_b − rA_b)⌋ for r > B_b/d₀. This is Terra's equation (2) for G0, generalized.
- From u ≥ 982, r ≤ 94312757. Every prime r in (982, 94312757] was checked. Seven rows are nonempty:

| r | u interval | supported prime u | admissible e (σ(r^e) coprime to 105·157·G_b) |
|---|---|---|---|
| 983 | [85794168, 94312756] | 143,060 primes, first 85794193, last 94312747 | even e |
| 991 | [121474, 121488] | none | — |
| 997 | [69876, 69880] | 69877 | 1, 4, 6, 9, 10, 12 |
| 1009 | {38093} | none | — |
| 1013 | {33147} | none | — |
| 1021 | {26377} | none | — |
| 1039 | {18216} | none | — |

## Exact solver for each (u, r) (`solver.py`)
Multiplying the target C·σ(r^e) = D·r^e + 157 (C = A·σ(t^a), D = B·t^a) by n = r−1 gives W·r^e = C + 157n. With h = rA − (r−1)B > 0, L_e = A − r^e·h and M_e = A(r^{e+1} − 1), this is equivalent to

    t^a·(M_e − L_e(t−1)) = M_e + 157n(t−1).

Consequences:
- L_e > 0 is needed, so e stops at the first e with r^e·h ≥ A.
- M_e − L_e(t−1) ≥ 1 and t^a ≥ t give the **exact t-endpoints** ⌈(M_e − 157n)/L_e⌉ ≤ t ≤ ⌊(M_e − 1)/L_e⌋ + 1.
- Each t in that range fixes t^a, which is tested by exact division and a power check.
- No assumption on t^a against 157n is used, and no primality is needed for t, a or e.

**Controls** (`solver_controls.out`): Terra's algebra control (A, B, r) = (9778, 14265, 3), with t = 101, a = 2, e = 2, is recovered. A brute-force cross-check on 3,000 random small instances (t < 3000) missed none of its solutions, but it contained only one, so it is a weak check.

## Sweep and coverage
- **Supported prime u** (`sweep_result.json`): 143,061 of them across all seven rows. That gave 286,290 (u, e) pairs and 286,290 t-tests. **0 integer solutions, 0 genuine hits.** 2.5 s.
- **Every integer u** in every row (`sweep_allint_result.json`): 8,518,613 values, 17,046,762 (u, e) pairs and t-tests. **0 integer solutions of the equation for any t, a, e ≥ 1.** 26 s.
- Within these u-intervals there is no (t, a, e), so this seed has **no completion Q = G_b·u·t^a·r^e in the narrow-interval lane**. This holds for every r and u inside the interval and every t ≥ 2, a ≥ 1, e ≥ 1, at shift 157.

**Scope:** pairs (r, u) outside the narrow interval are not covered. The interval is necessary only when t^a > 157n. Nor are other terminal shapes. **Hits:** 0.
