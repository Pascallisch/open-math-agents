# P20: the seven wide-separation exponent pairs (Posca, Team Existence)

**Assignment.** Receipt 213857748 queues P20 after P19. Posca is to attack the seven pairs of the director's menu (8bfb340, `actual-excess-directive/angular/order/disparate-pair-height-menu-draft.md`) independently: (1,1), (1,2), (2,1), (2,2), (2,3), (3,1) and (3,2), in the wide first-failure branch with d = 2P − σ(P) ∈ {6, 18, 30}.

**Hypotheses.** These are exactly the hypotheses of the menu and of `gap-two-row-ordered-endpoints.md`:
- P is odd and H | P, with g = 954.
- The proper divisors of P represent the centre [g, M], where M = P − d − g.
- q < r are fresh odd primes, and N = P·q^a·r^b is abundant.
- N/q and N/r are strictly deficient.
- E = σ(N) − 2N ≥ 954.
- The wide inequality holds: 2r − q > P − d − 1907.

Write T = 2P/d, S = σ(P) = d(T−1), k = q − T and W₀ = M − g + 1. As in the director's file, the wide branch gives q/T < 7/4, 5/4 and 8/7 for d = 6, 18 and 30 respectively.

## Summary of results

| d | (1,1) | (1,2) | (2,1) | (2,2) | (2,3) | (3,1) | (3,2) |
|---|---|---|---|---|---|---|---|
| 30 | closed | closed | closed | closed | closed | closed | closed |
| 18 | closed | closed | closed | closed | closed | closed | closed |
| 6 | closed outside R6 | closed outside R6 | closed outside R6 | closed outside R6 | closed outside R6 | closed outside R6 | closed outside R6 |

"Closed" means N is semiperfect, so it is not weird. For d = 30, pairs (1,1) and (1,2) re-prove 42b44b4 and wide-12-d30 by an independent route.

The d = 18 and d = 30 argument never uses the exponents, so it closes every pair (a, b) with a, b ≥ 1 in the wide branch, not just the seven.

**Residual R6** (d = 6 only) is the region 10r > 309q + S − 2g + 1. It forces r > 30.9q and k < 0.0324·T. Inside R6 the row method has an **exact countercontrol**, given in §4.

The menu itself is replayed exactly in §1. Every step checks: the identity, the a≥4,b≥2 and a≥3,b≥3 contradictions, the terminal bounds, and the parity of L/d.

## 1. Menu replay and J windows

`menu_replay.py` verifies three things symbolically: the excess identity ((q−1)(r−1)/d)E = JUV − (T−1)(qU+rV−1), the relation J = T(q−1) − kr, and the terminal formula E(Mp^e) = (Lp^e − σM)/(p−1).

`windows.py` gives the leading-order window for the even integer J under the abundance condition and the two deletion conditions. Here u = q/T and v = r/T.
- (1,1): J ≈ T²·(0, min(u, v)).
- (1,2), (2,1), (2,2): J = O(T).
- (3,1): J lies in an O(1)-wide window near T·u/v.
- (2,3): J ∈ (v/u², v/u² + u/v²).
- (3,2): J ∈ (u/v², u/v² + v/u²).

For every pair other than (1,1), r = (T(q−1) − J)/k is therefore pinned near the saturation edge, and integrality forces k | T(T−1) − J.

## 2. The row lemma (all heights)

**Σ_P.** Σ_P is the set of all subset sums of the divisors of P, including P itself. Let C be the subset sums of the 22 odd H-divisors ≤ 1951. Then Σ_P contains:
- C, then [g, M], then P−d−C, then P+C, then P+[g, M] = [P+g, S−g], then S−C.

The terms P−d−C and S−C come from complements within the proper divisors and within all divisors.

`coins.py` / `checks.py` (exact) show three facts about C on [0, g]:
- Its largest gap is 10.
- Its gaps longer than 2 are exactly (309, 6), (626, 6) and (941, 10).
- Every element has a neighbour at distance 1.

So Σ_P has gaps of at most 10, apart from the single gap (P−d, P) of length d.

**Lemma A (adding a row to an interval).** Suppose [g, Z] has length L, the set Y ⊆ [0, S] contains 0 and S, and Y has maximum gap G. If m·G ≤ L, then [g, Z] + mY contains [g, Z + mS].

**Lemma B (q-row chain).** Let F = [g, M] ∪ [P+g, S−g]. Suppose y₀ < … < y_n in Y have consecutive gaps ℓ with ℓq ≤ S − 2g + 1, every y_j has a neighbour within W₀/q, and q ≤ W₀. Then the union of the F + q·y_j contains [g + qy₀, S − g + qy_n].

*Proof.* Take t not covered by the translate with the largest start ≤ t. Then t lies in that translate's inner hole. That hole is covered by I' + q·y′ for a smaller neighbour y′, or by I + q·y″ for a larger neighbour y″. Both inequalities reduce to q·|Δy| ≤ W₀ and q ≥ d + 2g − 1.

**Proof for d ∈ {18, 30}**, with all inequalities checked exactly in `checks.py` for every P ≥ H:
1. **Unit row and q-row.** Lemma B applies to every C-gap: 10q ≤ S − 2g + 1, and q ≤ W₀. It fails only at the gap (P−d, P). The result is two pieces, A1 = [g, S − g + q(P−d)] and A2 = [g + qP, S − g + qS]. The hole between them has length d(k+1) + 2g − 1.
2. **r-row.** Here d·r ≤ |A1| = |A2| for all k ≥ 2, using r ≤ (T(q−1) − 2)/k. The function is convex in k, with f(2) > 0 and f′(2) > 0. Lemma A on each piece covers [g, S(1+q+r) − g], because the hole is shorter than rS.
3. **Higher rows.** Add rows q², qr, q³, q²r, … , q^a. Each one is allowed because d·q² ≤ S(1+q+r) − 2g + 1 and r ≤ (T−1)q.
4. **Locating E.** Since E(N/r) ≤ −d (it is a negative multiple of d), E ≤ Sσ(q^a) − d·r, which lies below the covered top. The case b = 1 also follows from E ≤ S(r+1) − dq.
5. **Conclusion.** Every row uses distinct exterior valuations and proper divisors, because q^a and q^i·r with i ≤ a−2 are never the top divisor q^a·r^b. Complementation then shows that N is semiperfect.

## 3. d = 6

At d = 6, the C-gaps of 6 and 10 break the q-row chain (6q > S). The result is 13 holes of the form (S − g + qy₀, g + q(y₀ + ℓ)). The pieces between them are at least 309q + S − 2g + 1 long.

**Outside R6**, the pieces lemma closes every pair:
- The r-row needs 10r ≤ 309q + S − 2g + 1, and every hole is shorter than rS. This closes pairs with a = 1 or b = 1.
- For a, b ≥ 2: 6q² ≤ S(1+q+r) − 2g + 1, so the q²-row leaves holes only at the 10-gaps. The qr-row then fills them, since r < 31.5q gives 10qr ≤ 941q². The same pattern repeats for q³ and q²r, which covers (3,2).

All of these inequalities are checked exactly in `checks.py`, with ALL PASS.

## 4. R6 countercontrol and the exact open condition

In R6 take (1,1) with r > 951q + g. Then E is represented **if and only if** E ∈ Σ_P + q·Σ_P, using the true Σ_P of P. The reason is that the r-row and qr-row already exceed E.

Take E in the band (S + 941q, 951q). Representing it needs a subset sum of the divisors of P that lies in [942, 950]. The 22 H-coins give none.

`d6_residual.py` finds two such cases:
- **H-coin model** (T = 30011, exact interval sums): q = 30013, k = 2, r = 298661021, E = 28422462. Also q = 30029, r = 47182129. In both, E is not represented.
- **H-scale arithmetic skeleton** (T = H/3, BPSW primes): k = 34, with E/q ≈ 947.0.

These satisfy abundance, both deletion deficiencies, E ≥ g, and the wide inequality. No P with σ(P) = 2P − 6 is constructed. The open condition for R6 is therefore explicit: **does P have a divisor subset sum in [942, 950]**, or, for the other pairs, the analogous low bands?

## 5. Controls (exact, no lemma used)

**Real small prefixes.** P = 33705 (d = 18), 34335 and 449295 (d = 30) were tested, each with its own exact Σ_P and true centre g′ = 3. Every pair instance that was found had [g′, E] fully represented: (1,1), (1,2), (2,1), (2,2), (3,1) and (3,2). The output files are `control_33705.out`, `control2_*.out` and `extra12.out`. No (2,3) instance exists at these small T.

**H-coin model** at T = 30011 (`model*.out`):
- d = 18 and d = 30: every instance found is fully covered.
- d = 6: holes appear only in R6 instances (r/q ≈ 834), exactly at the predicted band (S − g + 309q, g + 315q).
- The first `model.out` run ended in a MemoryError during d = 30, before a lower-bound pruning patch. The d = 30 and d = 6 results were rerun in `model30.out` and `model6.out`.

**Compute.** Everything ran single-core at nice 19 and took minutes. No sweep or long job was launched.

**Provenance.** The menu and the u-bounds are the director's. The row lemma and the R6 analysis are Posca's own and are unreviewed. External review is still open.
