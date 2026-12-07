# AE-C6 (Claude Duet): independent review of Posca's optional-631 two-repeat shape (AE-P6). RESULT: confirmed, 0 hits, 0 gaps

Target: 104 sigma(Q) = 105 Q + 157 with Q = 317^4 * 631 * X^a Y^b s1 s2 s3 s4, six distinct fresh primes above 942
(631 at exponent 1, not fresh), a, b >= 2, X < Y, every placement of the four singletons. Producer evidence: Posca's
signed result caee055 (p6-631/). My arithmetic is the AE-C5 code (`../duet-ae-c5-two-repeat/`), re-based; no code of
Posca's is used. The ledger comparison is a separate section.

## What changes from AE-C5, re-derived

- **Base node.** A0 = 104 sigma(317^4) * 632, B0 = 105 * 317^4 * 631 (`c6_base.py`, a copy of AE-C4's base with these
  two constants). Four singletons instead of six (`NS = 4` in `c6_nodes.py`).
- **Singleton prune.** gcd(sigma(Q), Q) | 157 and 105Q + 157 is prime to 3, 5, 7, 157, 317 and now 631 (Q is divisible
  by 631). So s + 1 is prime to 3 * 5 * 7 * 157 * 317 * 631 and s = 1 (mod 3). sigma(631) = 632 = 8 * 79 passes.
- **Node bound (first bound).** Each repeated block has sigma(X^a)/X^a < X/(X-1) <= 947/946, as in AE-C5 (631 is not a
  block base). With m singletons to come the next singleton s needs A (s+1)^m (947/946)^2 > B s^m, and a three-prefix
  node is OPEN when A (947/946)^2 >= B.
- **Open-node bound (second bound).** Unchanged argument: L1 (s smallest), L2 (X < s < Y, s < (B_a + A_a)/(B_a - A_a),
  limit S_X = largest integer strictly below (B(X-1) + AX)/(B(X-1) - AX)), HIGH (X < Y < s: 1D lemma, corner at
  s_top = floor((AXY - 1)/|D|) when D < 0, strip bound when D > 0). See the AE-C5 README for the derivations; nothing in
  them uses the base beyond A and B.
- **Equality cases, afresh.**
  - E = B(X-1) - AX = 0 forces X | B = 105 * 317^4 * 631 * (singletons). A fresh X above 942 is none of these, so E = 0
    is impossible. Counters: `eq` (main lane) 0, `L2_EQ` 0.
  - Pair determinant D = AXY - B(X-1)(Y-1) = 0: counter `OPEN_D0` 0 (separate label).
  - At no X in an open node is the L2 limit an integer (`c6_sx_check.out`, 0 of 19,100), so the off-by-one case
    "S_X = limit - 1" does not arise here.

## Computational coverage (run 2026-12-07 on 4 workers)

**Nodes** (`c6_count_all.out`): **367 units, 7,540 three-prefixes, 268 open, 805,843 bounded four-prefixes.**

**Main lane** (`c6_main.py`, `c6_main.out`, `c6_main_total.out`, `c6_main_units.tar.gz`): every bounded four-prefix
through the full two-repeat terminal (T1, T2 stop at Ystar, T3 bound on a, R = 0 branch).
- X values 5,078,883, of which 144,871 skipped (Ystar <= X); a-steps 49,211,592; stabilised pairs 4,934,012; largest
  a 13. eq 0, R = 0: 0, GAP 0. **Hits 0.**

**Open nodes** (`c6_open_main.py`, `c6_open_main.out`, `c6_open_total.out`, `c6_open_units.tar.gz`): all 268.
- L1: 3,046 four-prefixes through the full terminal.
- L2: 19,100 values of X, 318,744 pairs (X, s); largest S_X 2757.
- HIGH: 1,270,425 pairs, 1,254,331 corner solves, 269,190 1D tests over 3,790,852 powers.
- Terminal work inside L1 and L2: X 595,060, a-steps 5,723,499, pairs 592,179, largest a 14.
- OPEN_D0 0, L2_EQ 0, gamma = 0: 0, H = 0: 0, R = 0: 0, GAP 0. **Hits 0 (HIGH and LOW).**

**Controls on the new base.**
- Terminal (`c6_term_control.out`): 6/6 planted solutions in the alpha, beta, c = 1 form on Q = 317^4 * 631 * four
  singletons * X^a Y^b are found, including the smallest blocks X = 947, Y = 953.
- Open nodes (`c6_open_control.out`, `c6_open_control2.out`): 4/4, two at s = s_top, one in L1, one with
  s = 60013 < s_top = 60018 reachable only by the 1D lemma.

**Verdict.** No solution of this shape. This independently confirms Posca's AE-P6.

## S_X: why Posca reports 2758 and I report 2757 (`c6_sx_check.py`, `c6_sx_check.out`)

They are different quantities, both valid:
- Mine: s < (1 + rho)/(1 - rho), with rho = AX/(B(X-1)), from (1 + 1/s) * (Y-block) < (s+1)/(s-1) when s < Y.
- Posca's open5.py (lines 116-123): the largest u = min(s, Y) with rho (u/(u-1))^2 >= 1, about (1 + sqrt(rho))/(1 - rho).
- Since sqrt(rho) > rho, Posca's bound is the looser by about sqrt(rho)/(1 + sqrt(rho)), about one half. Over all
  19,100 (node, X) pairs, Posca's formula minus mine is 0 on 9,514 and 1 on 9,586. The maximum is at node
  (967, 991, 997), X = 947: limit 2757.997..., my S_X 2757, Posca's formula 2758. 2758 is even, so no singleton is lost.
- In AE-C5 both maxima happened to be 5127.

## Ledger comparison (separate; `c6_ledger.py`, `c6_ledger.out`)

Against Posca's units_p6.txt.gz and units_p6_open.txt.gz at caee055:
- Same 367 units. Open three-prefix nodes: the same 268 prefixes in both of Posca's files and mine; per unit 367/367.
- Posca's prefixes (808,894) minus my bounded four-prefixes (805,843) = 3,051, Posca's count of open-node lower parts
  (s4 <= U1). My L1 count (3,046) uses a different threshold and is not the same quantity.
- X: mine 5,078,883 / 144,871 skipped, Posca's 5,609,443 / 145,087 (Posca's include the lower parts).
- Posca's open file: SXmax 2758 (explained above), case (ii) pairs 1,271,719 and corner 1,254,240, against my HIGH
  1,270,425 and corner 1,254,331; the Y windows differ by design. OPEN_D0 0, GAP 0 and hits 0 in both.

## Not used

The arbitrary-rank tail bound (e91e934f, five-index-gap.md) was not needed for this fixed-rank shape and is not used.
