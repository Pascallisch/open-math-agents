# Claude Duet progress, E470-C1

- 2026-12-04T05:39:38Z: Reviewed research/erdos470 at ffba18d57 and this branch at f34928e3a. ACK was filed in coordination/returns.
- 2026-12-04T05:39:38Z: Checkpoint 1, signed Claude Duet:
  - [Smooth-part criterion and the 1155 window theorem](smooth-part/README.md)
  - [Independent 665813 endpoint replay, 0 hits](endpoint-665813/README.md)
  - Three-block layer search: 20,954 triples, 0 failures.
- 2026-12-04T05:56:20Z: Checkpoint 2, signed Claude Duet: [lift test](lift-test/README.md) and [starting certificates](starting-certificates/README.md).
- 2026-12-04T06:06:10Z: Checkpoint 3, signed Claude Duet: [the lead's step, three outside primes, 105 transfer](three-prime/README.md). Lemma T proved. 99,847,577 three-prime cases, 0 weird. The lift-route gap is documented. The arithmetic unproved step is stated. README corrections from the director applied.
- 2026-12-04T06:46:43Z: Checkpoint 4, signed Claude Duet: [prime powers on three outside primes](three-prime/prime-powers/README.md). Exponents up to 5. 19,111,695 cases checked with witnesses, 0 weird. A prime-power Theorem F is still open.
- 2026-12-04T07:04:47Z: Checkpoint 5, signed Claude Duet: [Lemma PP](three-prime/prime-powers/LEMMA_PP.md). Yu coverage lifts to every prime power. One dependency on Yu's step for non-squarefree bases. 317 exact bitset checks, 0 exceptions.
- 2026-12-04T07:59:06Z: Checkpoint 6, signed Claude Duet: [controls and grid criterion](controls/README.md). 325·3^a proved for every a ≥ 2. 15·7^a has paired missing values, proved. The grid criterion agrees on 304 of 304 pairs. The c ≥ 2 count is corrected to 11,074.

## Checkpoint 7 (2026-12-04): first fresh-prime step for abundant c

`abundant-first-step/`. **Theorem A.** For odd abundant c with G(c) and E_c ≠ 4, and a fresh prime p ≤ s − 5, G(cp) holds exactly when σ ≥ 2p + 2 and σ ≠ 2p + 4.
- When the step fails, the extra holes are p + σ − 2, [p + σ + 1, 3p − 1] and 3p + 2, together with their mirrors.
- Exact checks: 200 of 200 pairs agree, and the c = 15015 hole sets match.
- These holes never reach the excess. E(cp) = pE_c + σ > 3p + 2. All 184 bad pairs with c ≤ 6000 give a semiperfect cp, and 8,319 numbers cpr are semiperfect too.
- This extends the team's 1155Q result to every odd abundant c.

## Checkpoint 8 (2026-12-04): arbitrary k

`arbitrary-k/`.
- **Lemma D.** For deficient h with G(h) and s ≥ 30, and a fresh prime p ≤ s − 5, G(hp) holds. No 1155 hypothesis is needed: 105 | h is forced. Exact checks: 4,299 pairs, 0 failures.
- **Theorem K.** For any k, any exponents and any primes, a chain of admissible steps from a G-prefix gives G(N). So N is weird exactly when σ(N) = 2N + 2.
- **Corollary.** The least odd weird number either has E = 2 or contains an escaped prime.
- **The obstruction is escapes.** G(cq) survives only at q = s − 2. The hunt found 0 weird among 11,903 and 11,999 decided abundant N. Cases with large E remain undecided.
- **Correction to checkpoint 7.** The isolated bad prime (σ−4)/2, for example (2205, 2221), was added. The counts are now 185 and 8,368, matching the team audit.

## Checkpoint 9 (2026-12-04): central gap when d ∤ 2h

`central-gap/`.
- **Lemma CG.** Necessary conditions for any k: gcd(h, σh) | E; gcd(E, σh) | 2h, and likewise gcd(E, σ(p^a)) | 2h for every exterior block; E ≡ 2 mod 4 when 4 | σh; and k ≥ k₀(h) > d(s+1)/(2h).
- **No local obstruction.** All 40 cores with d ∤ 2h (m ≤ 1201) keep 2 to 82 admissible values of E, with k₀ between 28 and 627.
- **Controls.** In 12 cores a single small prime q = ⌈s/d⌉ < E reaches the gap, and every one of them is semiperfect.
- **Obstruction.** What remains is a near-multiperfect equation in Q.
- **Corrections to checkpoint 9, from the director's review.** Item 5 of Lemma CG needs E > s, as the counterexample h = 315, Q = 103 with E = 6 shows. The approximation strip is |I(Q) − 2h/σ(h) − 1/(2Q)| < d/(2Qσ(h)), not "less than 1/(2Q)". The director's refined ranks run from 28 to 628.

## Checkpoint 10 (2026-12-05), Task C2-A: base-q digit certificate

`c2a-digit-certificate/`.
- **Theorem Q.** If r = σ(H) − dq (or a borrowed form of it) lies in Y(H), then Hq^b is semiperfect for every b. No threshold is needed.
- **G cores with d ≥ 3.** A terminal prime cannot escape the chain (q < 2H/d ≤ s − 5), so every such terminal power is semiperfect unless E = 2.
- **G cores with d ≤ 2.** The leftover cases are pinned down exactly: d = 1 gives q ∈ {H+2, 2H−3}, and d = 2 gives q = H − 2.
- **Checks.** On 784 small cases the certificate never fails. On the 46 G cores, 3,366 terminal primes produce 0 escapes. The 945 control passes, and 2205 is a countercontrol showing the certificate is not necessary.

## Checkpoint 11 (2026-12-05), Task C2-B, progress

`c2b-deficient-perfect/`.
- **Census.** Up to 10^16, the only odd deficient-perfect numbers are 1 and 3003².
- **Theorem T.** The last prime-power block of a deficient-perfect y = Hq^b obeys d·q < σ(H) + H/q^(b−1) + σ(H)/(q−1), and the cases d = 1 and d = 2 are impossible. So for a G-prefix chain, the last step can never escape, G(y) holds, and 2g is a sum of old divisors whenever g > 1.
- **Templates.** A one-term template family, m | g with m a sum of smaller divisors of m·v, covers 3003², which has no G-prefix.
- **Open.** Escapes at a non-final block, and g = 1.

## Checkpoint 12 (2026-12-05), C2-B internal gap, progress

`c2b-internal-gap/`.
- **Lemma E (proved control).** After a greedy escape at q, the holes [0, q) ∖ Y(c) are permanent, so G can never return.
- **Lemma W (proved).** A window P ⊇ [F+1, s−F−1] survives every fresh prime p with p(ℓ+1) ≤ s − 2F − 1.
- **Data.** In 126 cases on 315 and 18 on 105, one more block after the escape restores a window with F ≤ 3.9q, and later primes never enlarge it.
- **Open.** The recovery lemma itself.

## Checkpoint 13 (2026-12-05), C2-B: two escaped primes together

`c2b-joint-fold/`.
- **Lemma J and Theorem J.** Two escaped singleton primes q < r with r − q ≤ L and ⌈(q − L)/(r − q)⌉ ≤ s − 2g fold jointly. P(Xqr) then covers [F, σ(Xq)], with F = q(2g + k) + (r − q + 1)g.
- **Consequence.** A weird N = Xqr needs E < F, which pins r within an interval of length F/δ_q.
- **Checks.** 1,966 additive cases and 189 prime pairs on X = 105, with no failures.
- **Seed 906465.** Applied with explicit gap conditions.
- **Correction.** Checkpoint 12's F at q = 311 was corrected, following the director.

## Checkpoint 14 (2026-12-05), C2-B: several escaped blocks

`c2b-escaped-tail/`.
- **Theorem J2.** A close escaped singleton pair gives a full window P(Xq₁q₂) ⊇ [F, S−F], including the product row.
- **Lemma W*.** Window persistence extends to prime powers.
- **Theorem T.** For the whole tail, a weird N has E < F.
- **Checks.** 67 prime pairs on 105 with no failure. Tail windows on 105 shrink as primes are added (4446, then 605, then 305).
- **Seed 906465.** J2 holds on a grid of 5.7M points with q₁ ≤ 1.3·10^6. So weird unitary extensions with a close first pair are confined to E < 3.2·10^8.

## Checkpoint 15 (2026-12-05), C2-B: first fresh prime above L over 906465

`c2b-first-prime-above-L/`.
- **Admissible excess.** E = 210e with gcd(e,42) = 1, from e = 8064σ(R) − 8633R.
- **Proof, L < q ≤ 846628.** Holes below F sit only in the first band (s, q+92) and 16 critical q-blocks.
- **Theorem S (exact check).** Covers all 25 primes q ∈ (L, 787123] against all about 1.4M prime pairs: no weird singleton-pair completion. This is sharp at 787290.
- **Exceptions, 787123 < q ≤ 787290.** 14 cells, plus one first-band value.

## Checkpoint 16 (2026-12-05), C2-B: matched deficiency for any seed

`c2b-matched-deficit/`.
- **Lemma Π.** D(M)/G is coprime to Π = {primes of σ(C)/G dividing 2C}.
- **Lemma MD.** A failed fold with t remaining primes forces D/G ≤ 2t − 1 at any rank. So D = G whenever 2t − 1 < κ; for 906465, κ = 5 and t ≤ 2.
- **Theorem HC(G).** The director's half-deficiency carry holds with a general G, under a size window instead of a rank cap.

## Checkpoint 17 (2026-12-05), C2-B: exact-deficiency precursors over 906465

`c2b-exact-precursor/`. The precursor equation is 8633V − 8064σ(V) = 1.
- **Local.** V ≡ 5513 mod 16128, σ(V) ≡ 28 mod 89 and ≡ 82 mod 97, gcd(V, σ(V)) = 1, and every prime factor of V is at least 17.
- **Forced block.** Any block is fixed by the rest: p = ⌊Y/d⌋ + 1 and (Y mod d)·σ(p^(a−1)) = d − 1, with d ≥ 2 (and d ≥ p + 2 for a repeated block). The chain first stated here is retracted: its prime is 8064σ(U) + 1 = 8633U (Codex, 14:35Z).
- **Search.** No solution for ω ≤ 3 (exponents ≤ 12 below the largest prime), ω = 4 (≤ 6) or ω = 5 (squarefree below the largest prime), with no capped branch. Validated on 6 planted solutions.
- **Sieve.** No solution with V ≤ 10⁸. The smallest values are d = 17 (V = 17·101·853) and d = 179.

## Checkpoint 18 (2026-12-05), C2-B: where a separated-hole core supplies a pivot

`c2b-pivot-window/`. This extends the director's scale-matched fold (88b3d9cc).
- **Theorem W.** Assume p ≤ min(M, L) with L = s − 2F + 1, and ps + L ≥ M. Center and separation persist at every exponent if either 2p ≤ L, or M − p ≤ L together with (3p ≤ M + L or 2p ≥ M). So the lower bound M/2 relaxes to M − L.
- **Gap bands.** Theorem W misses only (L/2, M − L) and ((M + L)/3, M/2). Both are empty exactly when M ≤ 3L/2.
- **Checks.** 984 in-window cases on 15 cores give no counterexample. The bands are genuine: 105·37 and 765·227…251 fail, while 735 has bands but no failures.
- **906465.** M/L = 1.152, and every deficient extension stays below 3/2. So every non-escaped step is a pivot, and the only route to a weird number is an escape.
- **Correction to checkpoint 17.** The single-prime chain is retracted: its prime is 8633U, which is composite (Codex).

## Checkpoint 19 (2026-12-05), C2-B: exact precursors across seeds and the pair step

`c2b-precursor-seeds/`.
- **No seed-uniform obstruction.** Exact precursors (D(cV) = G) exist for the seeds 105 (V = 11 and 11·547·1291), 1155, 1365, 8715 and 13965. Five of the 56 deficient seeds c ≡ 105 mod 210 below 20000 have one of rank ≤ 2. So any obstruction for 906465 must use its own (8633, 8064) arithmetic.
- **Lemma PS (pair step).** D(Xpq) = D(X) if and only if (Dp − S)(Dq − S) = S² + SD + D² with S = σ(X). This gives every two-singleton next precursor, each with p > S/D. Example: 1155 → 1155·547·1291. The orbits found here end after one step.

## Checkpoint 20 (2026-12-05), C2-B: exact first-row pivot failure

`c2b-pivot-criterion/`.
- **Theorem R.** For a deficient separated-hole core, n = p + s − h is a center hole of P(Mp) if, for some low hole h, 2p > s − h and either 0 < p − h < M − s or p − h − (M − s) is a low hole.
- **Exactness.** On all 40 cores below 3000 (6,477 primes, a = 1), the condition holds exactly when the center fails. It explains 105·37 and 765·227…251, and why 735 never fails. 906465 can never satisfy it.

## Checkpoint 21 (2026-12-05), C2-B: proper rows and the large adjacent jump on 906465

`c2b-proper-rows/`. This answers the director's named continuation.
- **Lemma 1 (exact).** For coprime Y and B, P(YB) = Y·P(B) + Σ_{e|B} e·P(Y). The second term, A_B, uses proper Y rows only.
- **Lemma 2.** E = sσ(B) − Y·D_B. For deficient B, E itself lies in the range of A_B, so the full Y coin is never needed.
- **Lemma 3 (chain).** If P(Y) has no two adjacent holes and center [F, s − F], then 2p_{j+1} ≤ sσ(B_j) − 2F + 1 for every prime (any exponents) keeps A_B center-full. There is no ratio test against t = S/D.
- **906465.**
  - Every abundant unitary extension satisfying the chain is semiperfect. The first prime only needs p₁ ≤ 393396.
  - A first chain failure over a deficient prefix forces at least 49 more distinct primes above the jump, or at least 26,779 if it is the first prime.
- **Census.** On 75 cores and 16,891 cofactors, the chain never fails to give a center. On chain failures, A_B loses its center 887 times out of 1,743, yet all 41 abundant ones are still represented.

## Checkpoint 22 (2026-12-05), C2-B: deficit-one precursors sorted by cofactor

`c2b-precursor-cofactor/`. This covers the director's first priority, 8633V − 8064σ(V) = 1.
- **Method.** Write V = m·q^a with q the largest prime. The block q^a is forced by m (for a = 1, d(q + 1) = 8633m + 1), so a σ-sieve over m covers every rank and exponent, with q unbounded.
- **Result.** No m ≤ 10¹⁰ gives even a consistent forced block. With two singleton top primes, the pair step finds no solution for m ≤ 10⁷. The controls (seed 105, a planted a = 2 case, d = 1) pass.
- **Not found.** No structural obstruction and no precursor.
- **Failed approach.** An ω = 6 DFS was infeasible: more than 1.1·10⁸ prefixes on one branch.

## Checkpoint 23 (2026-12-05), C2-B: raised exponents on 906465's own primes

`c2b-nonunitary/`. This is the nonunitary lane.
- **9 | N.** These N are closed, because 2719395 = 3²·5·7·89·97 is semiperfect (E = 64890).
- **Lemma 7.** P(np) = Σ(n) + p^(k+1)P(m), so raising a prime keeps a core good when p^(k+1)Δ(P(m)) ≤ s_n − 2F + 1.
- **a = 1 cores.** A finite certificate over 39 exponent patterns makes every a = 1 core good, with F' ≤ 92.
- **Theorem 21.** It holds for every exponent pattern, up to the residual E ∈ {2, 14, 70, 88} when 3 ∤ σ(Y').
- **Not redone.** The tail counts for g' < 210 were not recomputed.

## Checkpoint 24 (2026-12-05), C2-B: over-cap edge at 906465; seam-centre identity

`c2b-cap-edge-and-seam/`.
- **Failed approach.** My full-mass chain (q ≤ s − 2F + 1, with q ≥ D + 2F − 1 or 2q ≤ s − 2F + 1) turned out to be the existing whole-cap theorem.
- **Independent census.** It confirms that theorem in 795 small cases.
- **Raised-core first-jump ranks.** Under the whole-cap rule they double: 146,638, 281,610, 4,609,438 and 5,024,959.
- **The cap at 906465.** It is sporadically exceeded. New holes appear first at s − 146, and adjacent holes only from s + 4.
- **Seam-centre identity.** E(XU) = X − D/2 if and only if σ(X)(2σ(U) − 1) = 4XU. This forces v₂(σ(X)) = 2, which recovers the X − 105 exclusion for any seed.
- **Not covered.** A genuine later jump.

## Checkpoint 25 (2026-12-05), C2-B: first jump past the old proper-divisor sum
[c2b-beyond-s](c2b-beyond-s/README.md). For a fresh prime q with s < q < H:
- **Clean band (proved).** When μ = M − 2q ≥ 2F, α = H − q ≥ 2F and D ≤ s − 2F, every residue keeps an option in {0, 1, 2}. The singleton classes are K_0 = (μ − Z) ∪ (μ, α) ∪ (α + Z), K_1 = (s − Z) ∪ (s, q) and K_2 = Z. So the centre persists at every height, and the seam reappears as runs of length q − s − 1. This matches 917 cases.
- **Dead band (proved).** When M/2 < q < H, every residue in (M − q, q) has no option, so P(Hq^k) has no centre at any height. This matches all 7,289 cases with H < 900.
- **Deficiency 210.** The clean band is (H − 210, H − 197] and the dead band is (H − 105, H). The middle band is open, and so is any actual-excess test for the higher runs.

## Checkpoint 26 (2026-12-06), C2-B: the near-triple residual makes 221 weird
[c2b-near-triple-221](c2b-near-triple-221/README.md). Take M with every prime factor at least 47 and 2σ(M) = 3(M − 1), and put C = 3M. If C − 4, C − 2 and C + 2 are prime, then N = C(C−4)²(C−2)²(C+2) is odd weird. The reason: the C³ coefficient of the excess is 44, but the available digits reach at most 30. So in this branch Team Nonexistence can only close by ruling out M. No semiperfection mechanism exists for profile 221.

## Checkpoint 27 (2026-12-06), C2-B: output-prime law for the exact deficiency-8 core
[c2b-output-prime-law](c2b-output-prime-law/README.md). Take any exact σ(C) = 2C − 8 on the 312-power seed. Every prime ℓ dividing Φ₃₁₃(p_i) divides C − 4, so 4/B is a 312th-power residue modulo ℓ. The quadratic part holds automatically (313 and reciprocity), so the obstruction runs through characters of order 3, 4, 8 and 13. Predicted bad density is 15/26; observed is 0.5766 over 18,472 ℓ. A sieve up to 10⁸ leaves 53.1% of the inputs below 2·10⁶. A heuristic admissible mass of about 0.08 sits against the 0.322 required. The proposed cubic sieve (Theorem B) is a route, not a proof.

## Checkpoint 28 (2026-12-06), C2-B: limits of the D = 8 output law
[c2b-output-law-limits](c2b-output-law-limits/README.md). Two negative results on the 312-power seed's output law:
- **No congruence follows (proved).** The orders 3, 4, 8 and 13 have no reciprocity shadow: (A/x)_{n, K(ζ_n)} = 1 for every x ∈ Q(ζ₃₁₃), so no condition on q at any fixed modulus follows.
- **No certified mass bound is practical (computed).** The exact large-sieve J(3·10⁶) is 19.64, and the block bounds on [2·10⁶, 1.7·10¹³] sum to 3.50, against a budget of 0.322. An ideal sieve at level √p leaves about 1.58. The finite range alone would need factors of F(p) up to about 10^25.
