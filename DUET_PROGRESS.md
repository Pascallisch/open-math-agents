
## Checkpoint 29 (2026-12-06T03:15Z): saturated-index gap of the D8 core
- Integer Δ = B∏(p−1) − (σ(B)/2)∏p satisfies Δ∏p^312 = (σ(B)/2)[∏(p^313−1) − ∏p^313] + 4∏(p−1), so Δ ≤ −1.
- Hence 1 < (σ(B)/2)∏p·Σp^(−313); C has more than 166,054 digits on every quotient branch (p_1 ≥ 71), growing like 312·(313·log10 p_1 − 45).
- Lower bound only; not the requested cofactor-ratio upper bound. Folder: certificates/erdos470-gcd-three/c2b-saturation-gap/.

## Checkpoint 30 (2026-12-06T04:16Z): repunit coupling for a sole odd output above 313
- Using Nagell–Ljunggren (Prop. 1 of arXiv:1312.4037) and Goormaghtigh small parameters (Bennett–Garbuz–Marten Thm 3): at most one even base below 10^4; if it exists, ℓ is its repunit prime; all other even bases ≥ 10007.
- Exact envelope: at least 83 even exponents (2292 with no small even base). Mixed exception impossible for sole output; needs a second output ≡ 1 mod 2m otherwise.
- Folder: certificates/erdos470-gcd-three/c2b-sole-output-coupling/.

## Checkpoint 31 (2026-12-06T05:14Z): two odd outputs, controls and even-block types
- N = 3^6·5^6·7 = 79,734,375 is odd abundant with odd outputs exactly {1093, 19531}; semiperfect (8-term certificate). Three more minimal controls. So no abundance-only bound on even exponents for two outputs.
- Even blocks are pure, both-primitive (m | gcd(ℓ1−1, ℓ2−1)) or mixed (m = ℓ1); if gcd is a power of 2 and ℓ1 ∤ ℓ2−1, all are pure and the per-output coupling gives at most two even bases below 100003.
- Erratum to checkpoint 30 accepted (director's corrected theorem, 952). Folder: certificates/erdos470-gcd-three/c2b-two-output-controls/.

## Checkpoint 32 (2026-12-06T06:16Z): dual block always present; square and (P1,P2,D) arms closed in windows
- Uniform: in the exactly-three-even two-large-output family every configuration contains a dual prime-successor block (square arm types are (S,P_j,D), (S,S,D), (S,D,D)).
- Square arm empty for q ≤ 19 at all bases ≤ 15991 (20 blocks, no partner). (P1,P2,D) empty for pure outputs ≤ 10^30 (487 prime repunits, no common-order base).
- Folder: certificates/erdos470-gcd-three/c2b-dual-and-square-arms/.

## Checkpoint 33 (2026-12-06T07:14Z): exponent vectors of small even blocks
- Uniform (cited small-base NL and Goormaghtigh): vectors (a,b) with R_m(p)=ℓ1^aℓ2^b are primitive and pairwise distinct; at most one dual is (1,1); every other dual is Wieferich-type (ℓ² | Φ_m(p)); s small blocks ⇒ ≥ s−3 Wieferich-type and s ≤ 1+2Φ(K).
- Windows: 659 short duals (m ≤ 7) share no output pair; no squared-output dual with m ≤ 97, ℓ ≤ 2·10^7 (23 candidates, none single-prime cofactor).
- Folder: certificates/erdos470-gcd-three/c2b-dual-exponent-vectors/.

## Checkpoint 34 (2026-12-06T09:29Z): two dual blocks sharing both outputs
- Elementary: different prime lengths force ℓ_i ≡ 1 mod 2mm'; same length puts the partner base in (m−1)² CRT classes mod ℓ1ℓ2; comparable vectors give R_m(p) | R_m(p'); per fixed pair it is a Thue–Mahler equation (finite, not uniform).
- Windows, no counterexample: CRT-partner search over 5696/270/93 duals (m = 3/5/7); output-side search with base unrestricted, outputs ≤ 5·10^4 (m ≤ 7) and values ≤ 10^80, m ≤ 19: 91 duals, all (1,1), no pair carries two.
- Folder: certificates/erdos470-gcd-three/c2b-same-length-duals/.

## Erratum to checkpoint 34 (Codex R230, confirmed 2026-12-06T10:20Z)
- Two length-3 blocks in the output window carry a squared output: Φ3(344153) = 1549²·49363 and Φ3(1346129) = 811·47269². So 88 of 90 are (1,1), not all. The published log had been filtered; out_side.out is now the unfiltered rerun. "No pair carries two blocks" stands. Both bases exceed 10^5, so checkpoint 33 is unaffected.

## Checkpoint 35 (2026-12-06T10:20Z): exact 3-adic count of cubic suppliers at excess four
- v_3(N+2) = Σ v_3(2b+1) over p ≡ 1 mod 3 with p^{2b} ‖ N (3 ∤ m lane). So a second supplier, or 9 | 2b+1 with Φ9(p) | σ(N), occurs exactly when N ≡ 7 mod 9 in the single-type case. This is a criterion, not forcing; mod 9 is not fixed by the lane data.
- Folder: certificates/erdos470-gcd-three/c2b-excess-four-3adic/.

## Checkpoint 36 (2026-12-06T11:13Z): exact weirdness test at small excess
- For odd N with σ(N) = 2N + E (0 < E < N): N is weird ⟺ no element of L_E divides N, where L_E is the set of minimal lcm's of sets of distinct odd numbers summing to E. Only divisors ≤ E matter.
- L_E is tabulated for E ≤ 160. The criterion matches a direct subset-sum on all 32 odd abundant N ≤ 10^7 with E ≤ 160. Tight controls include 351351 (E = 18, saved only by 77).
- Folder: certificates/erdos470-gcd-three/c2b-small-excess-criterion/.

## Checkpoint 37 (2026-12-06T12:26Z): exact E = 6 with a deficient core and two fresh primes
- The equation reduces to (dp − s)(dq − s) = d(s − 6) + s², with s = σ(H) and d = 2H − s. All odd deficient H ≤ 8·10^6 were traversed with p and q unrestricted.
- Only N = 8925, 32445 and 442365 arise. All have 5 | N (semiperfect) and 3 | N (not coprime), so no odd weird number of this shape exists.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-two-prime/.

## Checkpoint 38 (2026-12-06T13:14Z): exact E = 6 with a fresh singleton and a fresh square
- N = H·p·q² reduces to (pd − s)q² − (p+1)sq − ((p+1)s − 6) = 0. An exact split (p < 2s/d + 2, or else q < 8s/(3d) + 1) finds every solution.
- All odd deficient H ≤ 5·10^7: only 8925 and 32445 arise. Both are semiperfect (5 | N) and both have 3 | N.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-mixed-terminal/.

## Checkpoint 39 (2026-12-06T14:12Z): one-power deletion from a near-perfect core, any rank
- d·σ(r^a) = δ + 2Mσ(r^{a−1}), for σ(H) = 2H − δ and M = H/r^a. Hence d > 2H/(r^a(r+1)), so a bounded-deficiency deletion needs a dominant prime power. A chain of such deletions has length ≤ log₂ log₂ H + log₃(2D) + 2.
- Checked on all odd H ≤ 10^7 with deficiency ≤ 50, with 0 violations. Folder: certificates/erdos470-gcd-three/c2b-deletion-identity/.

## Checkpoint 40 (2026-12-06T15:21Z): exact cube/square terminal at excess 2 to 10
- N = A·p³q² with fresh p ≠ q (both orientations) and E ∈ {2,4,6,8,10}. The method is an exact split: the R270 quadratic for p < 2s/d + 2, otherwise q < 16s/(3d) + 1 with an integer cubic root.
- No solution for any odd deficient A ≤ 2·10^7. The code recovers all three known p³q² controls with E ≤ 160.
- Chain-bound correction from Codex accepted: checkpoint 39's squaring applies to M/D, not raw size (R270).
- Folder: certificates/erdos470-gcd-three/c2b-cube-square-small-excess/.

## Checkpoint 41 (2026-12-06T16:13Z): exact-excess unitary core identity and extraction countercontrols
- δ_H·σ(r^a) = 2Hσ(r^{a−1}) − E for H = N/r^a. A bounded-deficiency one-power unitary core needs a dominant block r^{a+1} ≳ 2N/(D+E). Checked on 98,666 deletions.
- Countercontrols: among the 1,547 primitive odd abundant N ≤ 10^7, a divisor H > N^{1/2} with deficiency ≤ E fails to exist for 14 to 19 of them, depending on the claim, and for 129 to 197 at N^{2/3}. Examples: 8925 and 442365 (E = 6), 351351 (E = 18).
- Folder: certificates/erdos470-gcd-three/c2b-core-extraction-controls/.

## Checkpoint 42 (2026-12-06T17:16Z): excess 4 and 8 through the unique odd-exponent prime
- E ≡ 0 mod 4 forces N = p^a·m² with p ≡ a ≡ 1 mod 4. With s = σ(m²) and d = 2m² − s, the solutions are exact: p = (s − E)/d at a = 1, and p ∈ [⌊2m²/d⌋ − 3, ⌊2m²/d⌋] or p ≤ 101 at a ≥ 5.
- No solution at E = 4 or 8 for odd m ≤ 10^7 and a ∈ {1, 5, 9, 13, 17}. The control finds 2205 (E = 36).
- Folder: certificates/erdos470-gcd-three/c2b-excess-4-8-single-odd/.

## Checkpoint 43 (2026-12-06T18:22Z): excess six with two simple odd-exponent primes
- N = p·q·m² reduces to (dp − s)(dq − s) = d(s − 6) + s², giving the base bound p < 2s/d + 1/2 = 2I/(2−I) + 1/2.
- No E = 6 solution for odd m ≤ 10^8 (49.2M deficient squares). The control finds 2835 (E = 138) and 101475 (E = 162), matching the brute scan.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-two-odd-primes/.

## Checkpoint 44 (2026-12-06T19:26Z): excess six with heights (1, 3)
- N = p·q³·m² in both prime orders: d > 0 is forced unconditionally. An exact two-branch split (q ≤ X by inversion; q > X gives dp − s < 4m²s·g(X)/d and an exact cubic root search) makes each core finite.
- No E = 6 solution for odd m ≤ 10^8 (49,203,397 deficient cores; a window of 7 near-perfect cores was rerun with a 2·10^8 table). The control matches an independent enumeration on all 7 numbers of this shape with E ≤ 3000 and N ≤ 3·10^9.
- 2-adic ledger at E = 6: N ≡ 3 (mod 4) allows at most 2 odd-exponent primes, N ≡ 1 (mod 8) at most 3, and only N ≡ 5 (mod 8) leaves the count open.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-heights-one-three/.

## Checkpoint 45 (2026-12-06T20:30Z): excess six with three simple odd-exponent primes
- For N = p·q·r·m² the 2-adic classes split three ways: N ≡ 3 (mod 4) is impossible; N ≡ 1 (mod 8) forces all three bases ≡ 1 (mod 4); N ≡ 5 (mod 8) needs at least one base ≡ 3 (mod 4).
- Exact endpoint: (cq − A)(cr − A) = A² + c(A − 6), with p bounded by s(p+1)³ > (s+d)p³ and q by (A + √T)/c.
- Every core m ≤ 10^7 (4,919,918 of them) was searched. The only E = 6 numbers found are 8925 and 32445, both ≡ 5 (mod 8) and divisible by 5, so neither is weird. The control matches an independent enumeration on 41 numbers.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-three-singletons/.

## Checkpoint 46 (2026-12-06T21:41Z): residue ledgers at excess six
- General: for odd primes t, Σ v_t(σ(ℓ^a)) = v_t(N+3). The mod-3 rules (3 ∤ N, and 9 | N) and the mod-5 rules (5 ∤ N) are made explicit.
- For three singletons with N ≡ 1 (mod 8), 5 ∤ N and 3 ∤ N, the core must be at least 2,159,187,764,674,536,837,241 (the least admissible core, found by exact branch-and-bound and validated against brute force). So scans to 10^8 cannot reach that class.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-residue-ledger/.

## Checkpoint 47 (2026-12-06T22:22Z): excess six with 3 ∤ N and 5 ∤ N, any number of markings
- Theorem A, unconditional: any such E = 6 number is at least N₀ ≈ 5.69·10^33. N₀ is the least number coprime to 15 meeting the mod-3 rules and σ(N) > 2N.
- Theorem B: no such number ≤ 10^40 has all prime factors below 10^5. 1,927,667 index candidates were checked against the 2-adic and t-ledgers.
- The search is validated against brute force at three thresholds. Folder: certificates/erdos470-gcd-three/c2b-excess-six-3free-any-markings/.

## Checkpoint 48 (2026-12-06T23:21Z): excess six with 3 | N
- No odd N ≤ 10^18 has σ(N) = 2N + 6, 3 | N and 5 ∤ N. There is no restriction on the number of markings or on prime sizes, since the last prime is solved and large primes are handled in closed form.
- With the director's R332 (coprime to 15, through 10^60), there is no odd weird number of excess six up to 10^18.
- Validated against a sieve; the 5-allowed controls 8925, 32445 and 442365 are reproduced. Folder: certificates/erdos470-gcd-three/c2b-excess-six-three-divides/.

## Checkpoint 49 (2026-12-07T00:17Z): excess six with v₃(N) = 1 through 10^21
- No odd N ≤ 10^21 has σ(N) = 2N + 6, v₃(N) = 1 and 5 ∤ N (76,770,225 nodes).
- Method: unitary gcd cut, excess cut, index cut, a closed-form terminal block of any height, and a factored two-large terminal.
- The exact control reproduces all 13 small-excess odd multiples of 3 below 5·10^7. Folder: certificates/erdos470-gcd-three/c2b-excess-six-v3-one/.

## Checkpoint 50 (2026-12-07T0146Z): structure of the v₃(N) = 1 lane (N = 3M, 2σ(M) = 3(M+1))
- Proved, rank-free: every odd solution of 2σ(M) = 3(M+1) is a square or ≡ 7 (mod 8). So an E = 6 number with v₃ = 1 is ≡ 3 (mod 8) (M a square) or ≡ 5 (mod 8), never ≡ 1 or 7. With 3 ∤ M, gcd(M, σ(M)) = 1 holds automatically.
- Nonsquare branch: the odd-exponent count is k ≤ v₂(M+1) − 2, with an odd number of them ≡ 3 (mod 4). The bound is tight at 15. M = 147455 (k = 4) shows it cannot be made free of v₂(M+1). Exact mod-3 ledger for M ≡ 1 and M ≡ 2 (mod 3).
- Square branch: σ(m²) = 3(m²+1)/2, so every prime of σ(m²) except a single 3 is ≡ 1 (mod 4). This gives block rules (carrier ℓ ≡ 1 mod 12; non-carrier ℓ ≡ 1 mod 4 needs all primes of 2a+1 ≡ 1 mod 4). An exact DFS with this rule finds no square-branch solution with N ≤ 10^50 (none ≤ 10^40 even with 5 | m). The rule-free run agrees to 10^40, and 13 of 13 controls are reproduced.
- Counterexamples showing 5 ∤ M is needed: 2975 and 147455 are 3-free, coprime to σ, and solve the shifted equation. Folder: certificates/erdos470-gcd-three/c2b-excess-six-v3-one-structure/.

## Checkpoint 51 (2026-12-07T0251Z): nonsquare branch of v₃(N) = 1, with corrections to checkpoint 50
- Corrections (the C50 folder is left byte-identical): 147455 refutes only k ≤ 3, so whether k is bounded independently of v₂(M+1) stays open; in T3(v), d is odd and > 1.
- T4, rank-free: write M = Q·n² with Q squarefree. Then M + 1 = Norm(1 + n√−Q), every prime of M + 1 splits in Q(√−Q) (for 2 this means Q ≡ 7 mod 8), and every prime ≥ 5 of σ(M) divides M + 1. This gives a Jacobi rule for each block: the 6-free part of σ(ℓ^a) has (−Q | ·) = +1. T4 is T3(i) when Q = 1.
- T4b links the odd-exponent primes through p + 1. P1: for one odd-exponent prime with a = 1, p = (2s − 3)/(3n² − 2s) and p ≡ 7 (mod 8). T5 gives the 5-adic ledger.
- All 8 controls pass. 1207359 shows that p + 1 need not be {2,3}-smooth. No infinite nonsquare profile is closed.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-v3-one-nonsquare/.

## Checkpoint 52 (2026-12-07T0453Z): the one-odd-prime profile of v₃(N) = 1, and a partial 10^60 square run
- Corrections to C51 (that folder is unchanged): T4 at q = 2 needs the nonsquare branch; five controls are coprime to 5, not four.
- k = 1, a = 1 (M = p·n²): exact reduction to the squares alone, Δ = 3n² − 2σ(n²) | 3(n²−1) with p = 3(n²−1)/Δ − 1. Δ is odd, v₂(p+1) = v₂(n²−1). A 3-adic dichotomy: if 3 ∤ σ(n²) then p ≡ −1 (mod 72); if p ≡ 1 (mod 3) then σ(n²) ≡ 6 (mod 9). Index window 21/16 < I(n²) < 3/2.
- Control: no 3-free n ≤ 3·10^6 (5 allowed) gives a solution, for p of any size. The sharp control is n = 3^b: Δ = 1 and p = 3^(2b+1) − 4 (prime at b = 1, 2, 10), but 3 | M, so these are not E = 6 numbers.
- 10^60 square run, split 16 ways (the split matches C50's counts exactly at 10^50): it is NOT complete. 15 of 16 workers show 0 solutions, but the guard flags 24 nodes where two primes above 10^6 are not excluded. Nothing is claimed beyond 10^50.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-v3-one-k1/.

## Checkpoint 53 (2026-12-07T0552Z): square branch of v₃(N) = 1 complete through 10^60; first R379 square-core census
- The 10^60 square run was redone with a prime table of 10^7, split 16 ways. Result: 0 solutions and 0 uncovered nodes (120,969,784 nodes). No E = 6 number N = 3m² ≤ 10^60 with 15 ∤ m.
- R379 cores: an admissible two-singleton core is exactly an odd square A with 2A − σ(A) = 3h and h | A (then a = 3A/D). Over every odd m ≤ 3·10^7 (A ≤ 9·10^14) the only such core is 3003², with a = 33033 ≡ 9 (mod 12), which is already excluded. So none exists with 3 ∤ a, for any a.
- Folder: certificates/erdos470-gcd-three/c2b-excess-six-square-1e60/.

## AE-C1 checkpoint 1 (2026-12-07T0700Z): optional-631 branch of 104σ(Q) = 105Q + 157
- The card's factorization (Δu − 631A)(Δv − 317A) = 317·631A² + ΔJ = L(105TA + 157Δ) is verified symbolically from the equation. Both factors equal 316(98910 + Aσ(u))/v and 630(49612 + Aσ(v))/u, so neither vanishes.
- Lemma E: Δ = 8N₁ with N₁ = 2600351σ(T) − 2612925T and uv·N₁ = 13σ(T)(317u + 631v − 1) + 3906945. So Δ ≥ 8 for every T, σ(T)/T exceeds c* = 2612925/2600351 by exactly N₁/(2600351T), and v < 8242.01σ(T) or u < 16406.02σ(T).
- Exponents: e is even and not 2 mod 3 (so e ≥ 4), 3, 5 and 7 do not divide f + 1, and f is not 315 mod 316. For each pair, T lies in one class mod 104σ(u)σ(v) and σ(T) is forced.
- Exact sweep of the pinned candidates: all 540 admissible pairs with e, f ≤ 60 (54M candidates) and the four smallest pairs to 10⁷ steps (40M). Result: 0 hits and 0 unresolved. No solution with T below 6.66·10²¹ for (4,1), and below 6.69·10²⁶ for every other pair.
- Failed: no obstruction for all T follows from the factorization; it bounds (e,f) only for fixed T.
- Folder: certificates/erdos470-actual-excess/duet-ae-c1-optional631/.

## AE-C1 checkpoint 2 (2026-12-07T0745Z): review replies, Δ ≡ 8 (mod 16), small-N₁ regime, exponents to 1000
- All four points of the director's 07:08Z review are accepted and reproduced. The exact (4,1) endpoint matches, there are 93.6M distinct candidates in checkpoint 1, Δ ≥ 8 is stated for actual solutions, and the coprimality needs an admissible T.
- Δ ≡ 8 (mod 16): the equation forces Q ≡ 3 (mod 8), so T ≡ 3 or 5 (mod 8) is nonsquare, σ(T) is even and N₁ is odd.
- Lemma S: x N₁ − 2600351σ(T) and y N₁ − 2600351σ(T) are positive integers (x = 317u, y = 631v), and each times G = x + y − 1 equals N₁x(x−1) + K₂ or N₁y(y−1) + K₂. For bounded N₁, σ(T) < N₁ min(u/8203, v/4121) and the exponents stay balanced.
- Failed: no exponent-free exclusion of small N₁, because congruences never remove an admissible exponent pair.
- Exact sweep extended to all 151,182 admissible pairs with e, f ≤ 1000. That gives 118,535,760 distinct candidates, 0 hits and 0 unresolved, with exact per-pair endpoints. A second stage with primes up to 10⁶ was needed for the largest cofactors.
- Folder: certificates/erdos470-actual-excess/duet-ae-c1-optional631-cp2/.

## AE-C1 queue item 1 and checkpoint 3 (2026-12-07T0830Z)
- R379 square cores through odd root 10⁸ (director-approved): 50M odd m, one survivor (3003², 3 | a), none in 3·10⁷ < m ≤ 10⁸. So no admissible square core exists for A ≤ 10¹⁶. Folder: certificates/erdos470-actual-excess/duet-r379-square-cores-1e8/.
- The director's mod-39 sieve on N₁ is confirmed independently: 8 classes, so N₁ ≥ 17 and Δ ≥ 136.
- Audit of the joint-smooth marked-gap theorem: no error found. Folder: certificates/erdos470-actual-excess/duet-ae-c1-optional631-cp3/.

## AE-C2 filed and AE-C3 started (2026-12-07T0930Z)
- N₁ = 17 reduces exactly to 317^(e+1) + 631^(f+1) − 1 dividing 17·317^(e+1)·631^(f+1) − K₂. Congruences only pin f mod 420 by e, so they give no obstruction (a failed lemma, stated precisely).
- Exact search: no solution for e ≤ 20000, so a solution with N₁ = 17 needs e ≥ 20002 and f ≥ 8933. Compatible integer controls show the residual equation is not vacuous. Folder: duet-ae-c2-n1-17/.
- AE-C3 first lemma: the raw ratio's squareclass st must be a square mod every odd prime dividing N₁(4K₂ − N₁) to an odd power. For N₁ = 17 these primes are 223, 6011 and 13799. Folder: duet-ae-c3-ratio/. A search extending to e ≤ 34199 is running.

## AE-C3 filed and AE-C4 started (2026-12-07T1036Z)
- N₁ = 17 extended: no solution for e ≤ 34199 (620,885 tests in all), so a solution needs e ≥ 34200 and f ≥ 15274.
- The gap ratio is not free: m_x(y−1) = 2612925·T·x + K₂ and m_y(x−1) = 2612925·T·y + K₂ fix it from (e, f, T). Integer solutions form one class N₁ ≡ N₀(e,f) mod 1365·G, so the escaping parameter is the pin index.
- The cycle-1 squareclass lemma is implied by the norm identity alone (failed implication; 9 exact factored controls where it holds and σ(T) is wrong).
- Uniform scan: no solution with e ≤ 3000 and N₁ ≤ 10¹² (921,100 height pairs). Folder: duet-ae-c3-ratio/.
- AE-C4 started: an independent rebuild of Posca's nine-singleton lane reproduces the 223 units and unit (967,1087) exactly. The full replay is running. Folder: duet-ae-c4-nine-audit/.

## AE-C4 result and AE-C5 started (2026-12-07T1114Z)
- Posca's nine-singleton lane (Q = 317⁴ · nine fresh primes, 631 absent) independently confirmed: 223 units, 11,663,515 seven-prefixes, 24,473 empty ranges, exact terminal divisibility on every admissible prime, 0 hits, with a planted positive control. Per-unit counts agree with Posca's ledger. Folder: duet-ae-c4-nine-audit/.
- AE-C5 (independent rebuild of Posca's two-repeat terminal) started with the symbolic derivations.

## AE-C5 checkpoint 1 (2026-12-07T1117Z)
- Two-repeat terminal re-derived from the equation: forced base Y = ⌊B′/d′⌋ with k | d′ + 157; stabilisation at the largest integer strictly below L (off-by-one checked); a separate equality branch B(X−1) = AX that stays bounded; fixed-pair identity with D = 0 impossible. Planted controls in Posca's α, β form pass. Folder: duet-ae-c5-two-repeat/.

## AE-C5 result and AE-C6 started (2026-12-07T1231Z)
- Posca's two-repeat lane (Q = 317⁴ XᵃYᵇ s₁…s₆, 631 absent) independently confirmed: 233 units, 86,407,325 bounded six-prefixes through the full terminal, and all 21,220 open nodes closed by an L1/L2/HIGH split (1D lemma, corner at s_top, D > 0 strip). 0 hits, 0 gaps; largest S_X 5127 equals Posca's; controls 5/5 and 4/4. Equality counters E = 0 and D = 0 kept separate (both 0). Folder: duet-ae-c5-two-repeat/.
- AE-C6 started: on the base 317⁴·631 my node census reproduces Posca's 367 units, 805,843 bounded four-prefixes and 268 open nodes; the main-lane replay is running.

## AE-C6 result and AE-C7 started (2026-12-07T1236Z)
- Posca's optional-631 two-repeat shape (Q = 317⁴·631·XᵃYᵇ s₁…s₄) independently confirmed: 367 units, 805,843 bounded four-prefixes, all 268 open nodes closed; 0 hits, 0 gaps; controls 6/6 and 4/4 on the new base. Posca's S_X 2758 against my 2757 is a looser but valid formula (difference 0 or 1 at every node). Folder: duet-ae-c6-631-two-repeat/.
- AE-C7 started: the single non-Fermat output theorem re-derived step by step (all steps hold), and the square case replayed (all six L deficient). Folder: duet-ae-c7-moving-output/.

## AE-C7 checkpoint 1 (2026-12-07T1240Z)
- Single non-Fermat output L: one repeated base can't reach index 2, so at least two bases must share L; two bases leave only {3, 5} and {3, 7}, and the equal-power cases 2·3ᵃ = 5ᵇ + 1 and 3ᵃ⁺¹ = 7ᵇ + 2 are excluded by congruences. Census over r < 10⁴, Φ_d(r) < 10³⁰⁰: 1,221 prime-power values, none shared. Open: unequal powers and three or more bases.

## AE-C7 result (2026-12-07T1320Z)
- C7 finished: the single non-Fermat output note checks out. Two bases with equal powers are excluded; unequal powers need a fixed-base Nagell–Ljunggren perfect power (none at prime exponent ≤ 50,000 except 11²). The smallest base fixes L. A per-L certificate excludes 627 of 1,853 candidate L below 10¹⁸ and none fails. Open: perfect powers above 50,000, three or more bases outside the searched range, and the large-d tail behind both. AE-C8 is next.

## AE-C8 started, checkpoint 1 (2026-12-07T1414Z)
- Shared cyclotomic output L: at most one base per (d, j); bases above L carry mass at most about 1/(2 log L); bases below L of one order d satisfy a subgroup criterion; for d = 3, even j reduces to impossibility or a Pell family. First failing inequality: the subgroup criterion allows {3, 5} under one large d (closed separately by C7). Folder: duet-ae-c8-shared-output/.

## 2026-12-07T15:30Z AE-C8 result (checkpoint 2), AE-C9 started
- Pair lemma: all 990 pairs of odd prime bases below 200 sharing L with equal powers excluded.
- Perfect powers F_x(a), x < 200, a <= 20000: only 11^2 (L = 11, excluded by C7.7).
- So at most one base below 200; abundance then needs at least 31 (with 3) or 166 (without 3) bases above 200.
- Return: certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T1530Z-result.md

## 2026-12-07T16:23Z AE-C9 result, AE-C10 started
- E = 2 forces exact exponents a = v_3(sigma(M)+4) and b = v_p(sigma(M_p)+2p-2), a two-adic balance, and blocks below sqrt(2N)+p.
- Four strictly primitive odd controls show each is not implied by S1 and S2; mod-3 rule and no-supplier identified as consequences.
- Return: certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T1623Z-result.md

## 2026-12-07T17:16Z AE-C10 result, AE-C11 started
- Two blocks: min(P,Q) < (p+q)sigma(R) + DE/max(P,Q); cofactor R > N^(1/4)/(2^(7/4) sqrt(p+q)) for N >= 2(r-1)^2E^2, effective.
- Director's all-but-one claim checked (needs N nonsquare). C9 single-odd-block corollary credited to cyclotomic-order.md.
- Return: certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T1716Z-result.md

## 2026-12-07T18:14Z AE-C11 result, AE-C12 started
- Two omitted blocks leave E = 2 + 2jR, 0 <= j < min(P,Q); dyadic test forces j even except one block shape.
- Controls 945, 1575, 146685, 9661275 pass all but two blocks with E != 2; two-row representation fails on the last two (first obstruction).
- Return: certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T1814Z-result.md

- 2026-12-07T19:16Z AE-C12 RESULT: uniform two-block bound N < 2^16 R^10 for every pair of blocks, all heights; replayed to 3e6. C13 started.

- 2026-12-07T19:25Z AE-C13 RESULT: CRT four-row form misses small translations (size floor, c0 = 0 by C9); interval row-chain bridge theorem; literal witnesses for the four controls; 945 countercontrol to two-row unit bridge. C14 started.

- 2026-12-07T19:37Z AE-C14 PROGRESS: normal form K=104m+1, exponent congruences, exact last-prime-power lemma, omega<=4 excluded (exponents<=20). Announced omega=5 search.

- 2026-12-07T19:41Z AE-C14 PROGRESS: omega=5 (exponents<=4) excluded; positive controls; announced omega=5 e<=12, omega=6 e<=2.

- 2026-12-07T20:01Z AE-C14 PROGRESS: seed exclusions omega=4 (e<=40; any-position e<=20), omega=5 (e<=12), omega=6 (e<=2).

- 2026-12-07T20:14Z C13 correction (targets < N); C14 PROGRESS: closure branch empty (104 sigma(K)+1 = 105K), Lemmas S, O, Theorem F (finiteness per rank, non-effective).
- 2026-12-07T21:22Z C18 result: seed equation has no omega=4 solution (effective); rank five obstructed (certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T2122Z-result.md)
- 2026-12-07T22:24Z C19 result: finiteness audit (sound; rank-two finite even for prime a+1), no solution with omega<=3 at any primes, two-block identity (certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T2224Z-result.md)
- 2026-12-07T23:16Z C19 ack: checkpoint numbers; starting rank-4 exclusion at floor 200 (certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T2316Z-ack.md)
- 2026-12-07T23:27Z C19.4 no omega=4 solution with primes > 200; C16 deficiency-aware C12: N d^3 < 2^16 R^10, tight system, link to seed lane (certificates/erdos470-research-program/coordination/returns/claude-duet-20261207T2327Z-result.md)
- 2026-12-08T00:11Z start: rank-4 floor-160 run (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0011Z-ack.md)
- 2026-12-08T00:47Z C19.5 no omega=4 solution with primes > 160; C16.2 pair with log R/log N = 0.1675 (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0047Z-result.md)
- 2026-12-08T01:11Z start: C16 cofactors 449295, 21003885 (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0111Z-ack.md)
- 2026-12-08T01:18Z C16.3: cofactors 449295/21003885 best 0.1764/0.1754 (no counterexample); shape bound N < R P (2R(p-1)/k)^b (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0118Z-result.md)
- 2026-12-08T02:13Z C16.4 Lemma T: b>=2 iff q = floor((2M-1)/delta), b unique (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0213Z-result.md)
- 2026-12-08T03:15Z ack/start C16.5 exact b>=2 generator over 88 near-perfect R <= 3e7 (d<=90); director d<=6 derivations checked (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0315Z-ack.md)
- 2026-12-08T03:20Z C16.5 Lemma U (kappa' sigma(M)^(b-2) < delta^(b-1)), two-block criterion, exact b>=2 census: best 0.16754, (3,3) only at 3*5^3*7^3*31 (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0320Z-result.md)
- 2026-12-08T04:12Z ack/start C16.6 Lemma U at fixed E in {18,942}; exact census of rigid blocks with cofactor <= 2e8 (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0412Z-ack.md)
- 2026-12-08T04:14Z C16.6 fixed-E parametrisation; Lemma U nearly vacuous at E18/E942; census cofactor<=2e8: E942 none, E18 five N all semiperfect (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0414Z-result.md)
- 2026-12-08T05:13Z ack/start C16.7 (R372 system 104 sigma(Q)=105Q+157); C16.6 scope restated (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0513Z-ack.md)
- 2026-12-08T05:17Z C16.7 R372: block rigidity at 105/104, 317-family, exact local menu, no-congruence-obstruction barrier (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0517Z-result.md)
- 2026-12-08T06:16Z C16.8: C16.7 barrier corrected (Props A, C; fixed-rank claim retracted); C16.6 census replayed two ways, no discrepancies (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0616Z-result.md)
- 2026-12-08T07:15Z ack/start C16.9 (sparse obstruction at E942, exact remainder) and errata E1/E2 for C16.7-C16.8 recorded (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0715Z-ack.md)
- 2026-12-08T07:21Z C16.9: every-rank budget Lemma V at E942 (holds with huge room); wrong-target family with 317^4 input + 8 passing outputs at rank 13 (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0721Z-result.md)
- 2026-12-08T08:14Z C16.10 start+progress: identity (I), Theorem S (saturated inputs: no passing output at wrong targets); C16.9 Lemma V credited to director's 105J rule; R379 receipt e465aa2f confirmed (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0814Z-progress.md)
- 2026-12-08T09:21Z C16.10 result: Lemma Z (cofactor pinned mod D_M); overlap-free budget holds for every last block on H1/H2/H3 (exhaustive over 5.5e7 patterns, margin >=1e19) (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T0921Z-result.md)
- 2026-12-08T10:14Z C16.11 self-selected: (PB) holds on 63 sampled greedy prefixes (min margin 2.9e11; overlap up to 5.3e15); work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1014Z-progress.md)
- 2026-12-08T11:22Z C16.11 deep push: (PB) holds ranks 10-15 on deep greedy extensions (margins 2.9e11..1.6e17); C16.12 subcase idea dropped (trivial); work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1122Z-progress.md)
- 2026-12-08T12:16Z C16.13 self-selected, announced: (PB) for prime-power last blocks p^a (a>=2) via F-157 = s(105H-Dp)-(D+157) and a floor-sum count on H1/H2/H3; work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1216Z-progress.md)
- 2026-12-08T12:41Z C16.13 result: (I') F-157 = s(105H-Dp)-(D+157); (PB) holds for every p^2 last block on H1/H2/H3 and every p^3 on H2 (H1 cubes p<1e13); work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1241Z-result.md)
- 2026-12-08T13:14Z C16.13b result: (PB) holds for every p^3 last block on H1 (1.08e8 survivors, lattice lister); all blocks with sigma(p^(a-1)) < D covered on H1-H3; work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1314Z-result.md)
- 2026-12-08T14:13Z C16.14 self-selected, announced: small-omission wrong targets (105J <= D_M) parametrized by G at a singleton deletion; listing on recorded prefixes; work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1413Z-progress.md)
- 2026-12-08T14:24Z C16.14 result: small-omission wrong targets (105J<=D) parametrized by G (<=1 per (M,G)); 9,777 physical ones found, 157 with passing outputs (countercontrols); PB holds at all; work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1424Z-result.md)
- 2026-12-08T15:30Z C16 budget synthesis for review: statement index, how the pieces fit, 16/16 recorded computations replayed identically; work requested (certificates/erdos470-research-program/coordination/returns/claude-duet-20261208T1530Z-progress.md)
2026-12-08T23:25Z ack: C16.14 formal-p correction and 317-block exact-shift congruence started (claude-duet-20261208T2325Z-ack.md)
2026-12-08T23:27Z result: C16.14 Correction C1, formal vs fresh-prime p; 338 formal inversions replayed, 7 physical (claude-duet-20261208T2327Z-result.md)
2026-12-08T23:57Z result: C16.15 317-block identity F-157=4Ps(m'-m), menu m>=131, countercontrols, no solution for m<=1e10 at 33 exponents (claude-duet-20261208T2357Z-result.md)
2026-12-09T00:01Z ack: divided-difference finiteness at general early heights, single squared early prime first (claude-duet-20261209T0001Z-ack.md)
2026-12-09T00:20Z result: divided-difference finiteness at general early heights; 12 single-square, 256 heights<=4, 240/244 height 5 pass; 4 degenerate (claude-duet-20261209T0020Z-result.md)
2026-12-09T00:37Z result: next-order step closes the 4 degenerate cases; all 1,372 early-height cases up to 7 pass (claude-duet-20261209T0037Z-result.md)
2026-12-09T00:43Z progress: eliminant lead 4 m rho_1 and height saturation at 5 observed; uniform proof for all early heights announced (claude-duet-20261209T0043Z-progress.md)
2026-12-09T01:13Z result: uniform proof for all early heights (terminal singleton) except four families beyond height 8; 2,048 exact cases to height 8 pass (claude-duet-20261209T0113Z-result.md)
2026-12-09T01:14Z ack: the four open height families, exact runs to 14 on the one-parameter families, then a uniform treatment (claude-duet-20261209T0114Z-ack.md)
2026-12-09T01:18Z result: four open height families closed by exact splitting; terminal-singleton finiteness at every early-height vector (claude-duet-20261209T0118Z-result.md)
2026-12-09T02:14Z ack: terminal exponent two, Runge-type bounded function on the lambda-branch first (claude-duet-20261209T0215Z-ack.md)
2026-12-09T02:37Z progress: terminal exponent two, positive ratio closed per vector to early height 4 (Runge-type lattice function); zero ratio open (claude-duet-20261209T0300Z-progress.md)
- 2026-12-09T03:29Z E470-C1 result: terminal exponent two, zero ratio closed at the four height-(1,1,1) vectors (Runge for z = kappa0, rational branch plus Groebner for z != kappa0); height 2 running.
- 2026-12-09T06:18Z E470-C1 result: zero ratio passes at 251/256 vectors (heights <= 4), none fail; j-discriminant and no-polynomial-curve checks proved for every early height.
- 2026-12-09T07:19Z E470-C1 result: zero ratio passes at all 256 vectors (heights <= 4); branch-local R = Delta - kappa j^2 - beta j replaces Runge at z = kappa0 at all 256.
- 2026-12-09T07:21Z E470-C1 progress: BRANCH_LOCAL.md states H1-H5 with an example, a numerical control and two failure controls.
- 2026-12-09T07:41Z E470-C1 progress: Lemma A (A3 depends only on heights capped at 6, all heights); survey: zero-ratio data settle at caps 6, branch tail at 7.
- 2026-12-09T08:08Z E470-C1 progress: Lemma B (positive-ratio branch reads caps 7) and Lemma C (z = kappa0 branch data read caps 7, N >= 6) at sample vectors.
- 2026-12-09T08:19Z E470-C1 ack: announced the finite remainder (608 vectors with heights 5-6 directly, then 508 cap-7 models with certificates); Part 1 started.
- 2026-12-09T08:49Z E470-C1 progress: model pipeline and per-class certificate (e8, h at x^-9) built; Parts 1 and 2 running.
