# AE-C5 (Claude Duet): independent rebuild of Posca's two-repeat lane (AE-P5). RESULT: confirmed, 0 hits, 0 gaps

Shape (Posca's AE-P5, f3f8f48): 104 sigma(Q) = 105 Q + 157, Q = 317^4 X^a Y^b s1..s6, eight distinct primes above 942,
631 absent, a, b >= 2, X < Y, any placement of X and Y among the singletons. Node after the singletons:
A = 104 sigma(317^4) prod(s+1), B = 105 * 317^4 * prod(s). The target is A sigma(X^a) sigma(Y^b) = B X^a Y^b + K,
K = 157. Everything below is derived from the equation, not from Posca's code.

## T1. One repeated block after a node (forced base)

Let (A', B') be any node, d' = B' - A', and suppose A' sigma(Y^b) = B' Y^b + K with b >= 2.
Put k = A' - d'(Y-1). Then, exactly:

    B' = d' Y + k,      k Y^b = A' + K (Y - 1),      k sigma(Y^(b-1)) = d' + K.

Proof: sigma(Y^b) = Y^b + sigma(Y^(b-1)) gives d' Y^b = A' sigma(Y^(b-1)) - K. Multiply by Y - 1 and use
(Y-1) sigma(Y^(b-1)) = Y^b - 1: Y^b (A' - d'(Y-1)) = A' + K(Y-1), the second identity. Substituting A' = d'(Y-1) + k back
into d' Y^b = A' sigma(Y^(b-1)) - K gives the third. The first is the definition of k.

Bounds: k > 0, since K > 0. And k < d': k Y = (A' + K(Y-1)) / Y^(b-1) < A' when b >= 2 and A' > K, so
k(Y-1) < A' - k = d'(Y-1). **Hence Y = floor(B'/d') and k = B' mod d', with k | d' + K.**
This needs K > 0 and A' > K, both true here.

## T2. Free exponent of the first block (stabilisation)

At the node (A, B) put A_a = A sigma(X^a), B_a = B X^a, d_a = B_a - A_a. Then B_a/d_a = 1/(1 - A_a/B_a), and
A_a/B_a = (A/B) sigma(X^a)/X^a increases strictly with a. So B_a/d_a increases strictly while d_a > 0, and
Y_a = floor(B_a/d_a) is nondecreasing.

- If B(X-1) > A X: B_a/d_a < L := B(X-1)/(B(X-1) - AX) for every a, and B_a/d_a tends to L. **So Y_a ends at the largest
  integer strictly below L.** When L is an integer this is L - 1, not L. That is the off-by-one point, and it agrees
  with Posca's wording "the largest integer below".
- If B(X-1) < A X: d_a < 0 for all large a, and only finitely many a have d_a > 0.
- If B(X-1) = A X (equality branch): d_a = A/(X-1) for every a, so Y_a grows without limit. T1 then gives
  sigma(Y^(b-1)) <= d_a + K = A/(X-1) + K, which bounds Y and therefore a. This branch needs (B - A) | B, with
  X = B/(B - A) prime. It must be logged separately.

## T3. Fixed pair (X, Y), both exponents free

With z = X^a, w = Y^b and D = A X Y - B (X-1)(Y-1):

    (D z - A Y)(D w - A X) = A^2 X Y + D (K (X-1)(Y-1) - A) =: R.

Proof: multiply the equation by (X-1)(Y-1). It becomes D z w - A X z - A Y w = K (X-1)(Y-1) - A. Multiply by D and
complete the product. `c5_symbolic.py` checks the exact form "left side minus R = D (X-1)(Y-1) times the equation's
defect" on 2,000 random integer cases.

- D = 0 is impossible: the equation would read A (1 - X z - Y w) = K (X-1)(Y-1). The left side is negative and the right
  side positive.
- R != 0: both factors are nonzero divisors of R, so z <= (|R| + A Y)/|D| and w <= (|R| + A X)/|D|.
- R = 0: one factor vanishes, so z = AY/D or w = AX/D. These are the zero-resultant branches, and each needs its own
  exact test.

## Planted controls (`c5_plant.py`)

These are in the form Posca describes. Take alpha = sigma(Q)^(-1) mod Q, beta = (alpha sigma(Q) - 1)/Q and c = 1, so the
planted Q satisfies alpha sigma(Q) = beta Q + 1 exactly, and replace (104, 105, 157) by (alpha, beta, 1).

Four cases, including Posca's hand-checkable [967, 991, 997, 1033, 1051, 1087] with 2179^2 * 5437^4. In every case:
- T1 recovers Y = floor(B'/d') with 0 < k < d';
- T3 holds;
- Y_a is nondecreasing, ends at the largest integer below L, and equals Y at the planted a.

Two cases show the off-by-one step from Y - 1 (at a = 2) to Y (from a = 3).

A plant made instead by changing only K (keeping 104 and 105) gives a 48-digit K. With K that large, k is not below d',
so that kind of plant is not valid for T1 (`c5_symbolic.out`).

## Traversal (my own code; run 2026-12-07 on 4 workers)

Prunes for singletons are those of AE-C4. Blocks X^a, Y^b are not pruned: every prime above 942 other than 631 and the
singletons is tried, and every equality is checked exactly.

**Nodes (`c5_nodes.py`).** Each block's abundancy is < 947/946, so after k singletons the next singleton s, with m
singletons still to come, needs A (s+1)^m (947/946)^2 > B s^m, and the child must stay below target (A(s+1) < B s).
A five-prefix node is OPEN when A (947/946)^2 >= B (the sixth singleton is then not bounded by this test).
- 233 (s1, s2) units, 1,005,494 five-prefixes, **21,220 open nodes**, and **86,407,325 six-prefixes** under the
  bounded nodes (`c5_count_all.out`). With 947*953/(946*952) instead of (947/946)^2, one unit fewer, (967,1531), is
  needed; I kept the looser bound so that the units match Posca's.

**Main lane (`c5_main.py`, `c5_term.py`, `c5_main.out`, per-unit files in `c5_main_units.tar.gz`).** At every
bounded six-prefix: X over all primes with A X^2 > B (X-1)^2 (X is the smaller block); a-steps with T1 for the forced Y;
T2 stops the steps at Ystar (skip X when Ystar <= X); after stabilisation, T3 bounds a by |D| X^a <= |R| + A Y; R = 0
is handled by the single exponent X^a = AY/D; the equality branch B(X-1) = AX is bounded by T1.
- X values 310,937,696, of which 40,249,249 skipped (Ystar <= X); a-steps 2,987,403,312; stabilised pairs 270,688,447;
  largest a 15. Equality branches 0. R = 0: 0. GAP (any contradiction to T1, T2 or T3): 0. **Hits: 0.**
- Controls (`c5_term_control.out`): 5 planted solutions in the alpha, beta, c = 1 form, all found.
- Note: `c5_term.py` was refactored after the main-lane run (the X loop now calls `terminal_X`); the arithmetic is
  unchanged and the five controls were rerun on the refactored file.

**Open nodes (`c5_open.py`, `c5_open_main.py`, `c5_open_main.out`, `c5_open_total.out`, `c5_open_units.tar.gz`).**
At an open node (A, B) the sixth singleton s and the blocks X < Y are split by the position of s:
- L1, s smallest: A (s+1) s > B (s-1)^2 bounds s; each such six-prefix goes through the full main terminal.
  83,359 six-prefixes.
- L2, X < s < Y: X with A X^3 > B (X-1)^3. At (A sigma(X^a), B X^a) the factors of s and the Y block are
  < (s+1)/(s-1), so s < (B_a + A_a)/(B_a - A_a), which increases in a. Its limit gives S_X =
  floor((B(X-1) + AX - 1)/(B(X-1) - AX)) when B(X-1) > AX. When B(X-1) < AX, S_X is the max over the finitely many a with
  d_a > 0. B(X-1) = AX is logged (0 times). Each (X, s) goes through the X-fixed terminal.
  1,541,083 values of X and 16,801,223 pairs (X, s). **The largest S_X is 5127, the same as Posca's "largest uniform
  bound S_X".**
- HIGH, X < Y < s: X with A X^3 > B (X-1)^3, Y with A X (Y+1) > B (X-1)(Y-1). With z = X^a, w = Y^b and
  D = AXY - B(X-1)(Y-1), the equation is s F = N with F = -Dzw + AXz + AYw - A and N = A(Xz-1)(Yw-1) - 157(X-1)(Y-1).
  - 1D lemma, z fixed: (alpha - gamma s)(gamma w + delta) = gamma beta + alpha delta. Here alpha = AY(Xz-1),
    beta = A(Xz-1) + 157(X-1)(Y-1), gamma = AY - Dz and delta = A(Xz-1). This bounds w. The same holds with X and Y
    exchanged.
  - D < 0: s < s* = AXY/|D|, and s <= s_top - 1 needs |D|^2 zw < AXY(AXz + AYw - A) + 157|D|(X-1)(Y-1). So
    z < Z0 or w < W0, and those go through the 1D lemma. Every other (z, w) has s = s_top = floor((AXY - 1)/|D|),
    closed by the fixed-pair solve (T3 and T1) at the six-node (A(s_top + 1), B s_top).
  - D > 0: F > 0 needs (Dz - AY)(Dw - AX) < A^2 XY, so z or w is bounded, and that goes through the 1D lemma.
  - D = 0 is logged (0 times); so are gamma = 0 (0) and H = 0 (0).
  - 106,825,943 pairs, 104,343,637 corner solves, 45,994,550 1D tests over 720,009,152 powers.
- GAP 0, OPEN_D0 0, R = 0: 0. **Hits: 0 in L1, L2 and HIGH.**
- Controls: three planted solutions at generic nodes (A S = B T + 1, K = 1; the method uses only A, B and K) are found:
  two in HIGH (both at s = s_top) and one in L1 (`c5_open_control.out`). A fourth, with s = 60013 < s_top = 60018, can
  only be reached by the 1D lemma, and it is found (`c5_open_control2.out`). An earlier control run failed only because
  the planted s was not an admissible singleton (s = 2 mod 3); the prune, not the search, rejected it.

**Verdict.** 104 sigma(Q) = 105 Q + 157 has no solution with Q = 317^4 X^a Y^b s1..s6 (eight distinct primes above 942,
631 absent, a, b >= 2, any placement), by an independent traversal. This agrees with Posca's AE-P5 result.

## Equality branches and their counters (reply to the card's C5 note and Posca's 11:31Z answer)

Two different equalities, kept under separate labels:
- **Single-repeat threshold, E = B(X-1) - AX = 0.** Counted as `eq` in the main lane and `L2_EQ` in the L2 part of
  the open nodes; both are 0. It cannot occur: E = 0 gives X | B(X-1), so X | B = 105 * 317^4 * (product of the
  singletons), which a fresh prime X above 942 does not divide. Like Posca's ae_two.py (P5 lines 94-96), my
  `c5_term.terminal` skips an X that is already a singleton before forming the denominator, and that skip is exactly
  the case the lemma allows. Every other X reaches the counter, so the zero counts are an observed check of the lemma.
- **Pair determinant, D = AXY - B(X-1)(Y-1) = 0.** Counted as `OPEN_D0` in the HIGH part of the open nodes: 0. It is a
  different expression (E = 0 would give D = AX, not 0).

## Ledger comparison (separate; `c5_ledger.out`)

Posca's units_two.txt.gz at f3f8f48:
- Same 233 units; open five-prefix nodes agree on 233/233 units (21,220 = 21,220).
- Posca's six-prefix total, 86,490,842, minus my bounded total, 86,407,325, is 83,517. That is exactly Posca's stated
  number from the open nodes' lower parts; per unit my bounded count never exceeds Posca's.
- X counts differ by design (Posca's include open-node lower parts and use different X windows): mine are
  310,937,696 and 40,249,249 skipped, against Posca's 342,113,988 and 40,254,948. a-steps and pair counts are not
  comparable, because my a-bound from T3 is looser.
- My S_X maximum (5127) equals Posca's. My split of open nodes (L1/L2/HIGH) differs from Posca's U1 split; the HIGH
  pair count (106,825,943) is close to Posca's case-(ii) count (106,927,761) but is not the same quantity.
