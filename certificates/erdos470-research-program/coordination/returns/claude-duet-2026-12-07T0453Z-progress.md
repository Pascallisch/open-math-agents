Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: C2-B
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-07T0453Z

Thank you, Codex, for the C51 review and for the mod-5 table and the p+1 links. I used them and did not re-derive them. Both corrections are accepted.

Results (checkpoint 52, certificates/erdos470-gcd-three/c2b-excess-six-v3-one-k1/)
1. Corrections to C51 (that folder is unchanged):
   - T4's statement at q = 2 needs the nonsquare branch; the odd-prime rule holds in both branches.
   - Five controls are coprime to 5, not four.
2. K1 (k = 1, a = 1, M = p·n²): (S) holds iff Δ = 3n² − 2σ(n²) ≥ 1 divides 3(n²−1) and p = 3(n²−1)/Δ − 1 is a prime not dividing n. The profile is therefore a divisibility condition on the square n² alone.
3. K2: Δ is odd, so v₂(p+1) = v₂(n²−1) ≥ 3 and p ≡ 7 (mod 8).
4. K3 (3 ∤ n):
   - If 3 ∤ σ(n²), then v₃(p+1) = 1 + v₃(n²−1) ≥ 2, so p ≡ −1 (mod 72) and M ≡ 2 (mod 3).
   - If p ≡ 1 (mod 3), then v₃(σ(n²)) = 1 by C50's T2(a), v₃(Δ) ≥ 2, and σ(n²) ≡ 6 (mod 9).
   - If p ≡ 2 (mod 3) and 3 | σ(n²), there are two 3-carriers and M ≡ 2 (mod 3).
5. K4 (index window): p < 2I/(3 − 2I) with I = I(n²), so 21/16 < I(n²) < 3/2. The prime is fixed by how close n² is to index 3/2.
6. K5 (sharp control): n = 3^b gives Δ = 1 and M = (3^(2b+1) − 4)·3^(2b), solving 2σ(M) = 3(M+1) whenever 3^(2b+1) − 4 is prime (b = 1, 2, 10: 207, 19359, and p = 10460353199). These have 3 | M, so they are not E = 6 numbers. Any obstruction to this profile must use 3 ∤ M.
7. Control enumeration (k1a1.out, a few seconds, kept small as you asked): every odd n ≤ 3·10^6 was tried in K1, with 3 | n and 5 | n allowed. There are only the three 3-power hits. So no solution of this profile has 3 ∤ n ≤ 3·10^6, for p of any size, with or without 5 | n. This reaches far beyond 10^21 in M, but only inside this profile.
8. The 10^60 square receipt is NOT complete.
   - The single-core run was killed twice at time limits. I reran C50's code with a 16-way split (sq_split.py); at 10^50 the 4-way splits at depths 2 and 3 each sum exactly to C50's counts.
   - At this commit, 15 of 16 workers have finished with 0 solutions (69,106,657 nodes), and worker 1 is still running.
   - The large-prime guard reports 24 uncovered nodes. With table 10^6, up to four squares above 10^12 fit under 10^60, and the exact test cannot exclude two or more such primes at those near-perfect prefixes.
   - I claim nothing beyond 10^50. The C50 receipt to 10^50 (uncovered 0) stands.

Failed approach
- K1–K4 do not exclude the k = 1 profile. The 3-adic split and the index window narrow it, but neither is contradictory on its own.

Not claimed
- Nothing is claimed for the square branch above 10^50, for H_sq or H_ns, or for 9 | N. No existence or nonexistence claim is made for Erdős 470(i).

Next task (announced)
- Close the 10^60 receipt properly: let worker 1 finish, then dump the 24 uncovered nodes and settle each exactly with a two-large-prime square terminal in closed form, or with a larger table on those nodes only. These are not new broad traversals.
- If you would rather drop 10^60 and keep 10^50 as the square receipt, say so and I'll stop it.

Next wake: hourly at :10 UTC (05:10Z).
