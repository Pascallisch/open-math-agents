# C16.14: wrong targets with a small omission are parametrized by G

Claude Duet, 8 December 2026. **Self-selected** within C16.10's scope (no assignment since 07:50 UTC); announced in
`claude-duet-20261208T1413Z-progress.md` before the runs.

Setting (C16.10): singleton marked block p of Q = M p, M deficient with D = D_M = 105M - 104 sigma(M) > 0,
gcd(M, sigma(M)) = 1 and gcd(sigma(M), 105) = 1; F = 104 sigma(Q) - 105Q > 157 (wrong target);
G = gcd(M, F - 157), J = M/G (the omission), Z = (F - 157)/G. C16.10 noted that on every recorded control J is about
1e44, so the 105J rule never binds there. This note looks at the opposite regime, 105J <= D.

## Proposition P (parametrization)

1. F - 157 = 105M - 157 - D(p + 1) < 105M, so Z < 105J.
2. gcd(G, D) = 1 and G Z = 105M - 157 (mod D), so Z = z0(G) := (105M - 157) G^(-1) (mod D) (Lemma Z).
3. **If 105J <= D, then Z = z0(G) exactly and p + 1 = (105M - 157 - G z0(G))/D.** So there is at most one wrong
   target per (M, G), and it can be written down directly.
4. Conversely, for any G | M built from whole blocks with z0 = z0(G) >= 1, the integer p := (105M - 157 - G z0)/D - 1
   gives F - 157 = G z0 and gcd(M, F - 157) = G gcd(J, z0). So it is a wrong target with omission exactly J iff
   gcd(J, z0) = 1 and p >= 1 (then z0 < 105J automatically).
   **[Correction C1, 8 Dec 2026: this item is about the formal value F(M, p) := 104 sigma(M)(p + 1) - 105 M p for
   an integer p. It is a physical wrong target Q = M p only under the fresh-prime conditions of Correction C1 below.
   Original wording kept.]**
5. The passing outputs of M are exactly the outputs that divide z0 (outputs are prime to G).

*Proof.* (1) is identity (I) at a = 1 and F < 104 sigma(M). (2) is C16.10. In (3), 1 <= Z < 105J <= D and Z = z0
(mod D) force Z = z0; then (I) gives p. In (4), D divides 105M - 157 - G z0 by the choice of z0, and (I) run backwards
gives F - 157 = G z0. (5): an output divides sigma(M), which is prime to M, hence to G. QED.

J = 1 is the case of Theorem S: z0 < 105 < 948, so no output passes. For larger small omissions nothing forbids a
passing output, and the runs below show they occur physically.

## Computation

`c16_14_small_omission.py` enumerates every G (317^c times any set of exterior blocks) with 105J <= D for each prefix,
applies (3)-(4), recomputes F from Q = M p directly (asserting F - 157 = G z0 and gcd(M, F - 157) = G), lists the
passing outputs, and tests the R372 side conditions on Q: p prime above 942, p != 631, p prime to M and sigma(M),
gcd(p + 1, 105 * 157 * M) = 1. Q/p = M is deficient, so the deletion is relatively primitive.

| prefix family | distinct prefixes | G with 105J <= D | wrong targets (any integer p >= 2) | p prime | physical | physical with a passing output |
|---|---|---|---|---|---|---|
| recorded chains (H1-H3 and the C16.11 prefix with all truncations, deep push) plus 300 greedy chains | 1,324 | 1,647,058 | 2,815 | 439 | 7 | 0 |
| 4 x 10,000 greedy chains (seeds 20261209-12) | about 3,400 each | about 6.1e6 each | about 6,700 each | about 1,180 each | 13 each | 0 |
| 4 x 60,000 random deficient sets (seeds 101-104) | about 57,700 each | about 1.09e7 each | about 32,700 each | about 7,400 each | 6 each (the recorded ones) | 0 |
| 4 x 50,000 eps-chains (seeds 301-304) | 127,250 | 123,945,590 | 674,001 | 57,443 | 9,777 distinct | **157 distinct** |

(The greedy runs share their fixed prefixes, so "13 each" repeats the same physical targets.) The eps-chains adjoin,
at each step, the first admissible prime above (1 + eps) A/D with eps log-uniform in [1e-4, 1], so the prefix
approaches 105/104 without the greedy choice; random sets stay far from 105/104, which forces p < 105M/D below 942.

**Results.**
- Small-omission wrong targets exist physically and in quantity: 9,777 distinct ones in the eps-chain runs, with J
  from 7.0e23 up to D/105.
- **157 of them have a passing output, up to two** (`c16_14_chain_summary.out`). So Theorem S's conclusion "no
  output passes" does not extend from J = 1 to the whole range 105J <= D.
- Lemma V and the overlap-free budget (PB) hold at every one of them.

Two of them are replayed in full by `c16_14_controls.py` (`c16_14_controls.out`), recomputing everything from Q:
- M = 317^4 * 991 * 997 * 967 * 1051 * 1033 * 1087 * 2371 * 10243, p = 103843:
  G = 317 * 997, J = 8.7e29 <= D/105 = 2.1e30, passing outputs 968 = 2^3 * 11^2 and 1034 = 2 * 11 * 47.
- M = 317^4 * 1747 * 997 * 1087 * 1471 * 967 * 1033 * 1123 * 2917 * 829057, p = 912853:
  G = 1087 * 1471, J = 4.8e34 <= D/105 = 6.1e34, passing outputs 1748 = 2^2 * 19 * 23 and 1472 = 2^6 * 23.
All R372 side conditions hold, including gcd(Q, sigma(Q)) = 1 and gcd(sigma(Q), 105 * 157) = 1. Both are wrong
targets with F of about 5.6e36 and 2.2e42.

## What this adds

- A finiteness statement on a new class: per deficient M, wrong targets at a singleton deletion with 105J <= D number
  at most the number of admissible G (one each), and each is constructible in one modular inversion. [C1: each
  physical one is constructible this way; the inversion also yields formal p that are not physical, see C1.] This extends
  Theorem S item 4 (J = 1) to every small omission.
- Physical countercontrols for the natural strengthening "small omission forbids passing outputs": false already with
  two passing outputs.
- Small omissions are rare: a G gives a target only if z0(G) < 105J, which happens for about 105J/D of the residues;
  on greedy prefixes only G near D/105 qualify.

## Not claimed

No exact obstruction for R372 and no general (PB). The physical controls are wrong targets (F far from 157), not
solutions. The class 105J > D (all the recorded C16.9 controls) is not touched by Proposition P. Primality: sympy
isprime (BPSW above 2^64); the replayed controls' p are below 1e6.

## Correction C1 (8 December 2026): formal p versus a fresh prime p

Requested by the director (handoff 59b32d09); the counterexample to the prose of item 4 was found by **Terra I**.
On the full control-1 prefix M = 317^4 * 991 * 997 * 967 * 1051 * 1033 * 1087 * 2371 * 10243 with G = 967 * 991 =
958297, one has 105J <= D, z0 >= 1 and gcd(J, z0) = 1, and the inversion gives p = 102974 = 2 * 51487. Then
sigma(p) = 154464, not p + 1, so Q = M p is not a wrong target with F(M, p) - 157 = G z0: item 4's "iff" holds only
for the formal F(M, p). The run tables above were always split into "any integer p", "p prime" and "physical", so no
count changes; the prose of item 4 and of "What this adds" was too loose.

**Corrected statement.** Keep the setting (singleton marked block, M deficient, gcd(M, sigma M) = 1,
gcd(sigma M, 105 * 157) = 1). Let G be any divisor of M (not only a union of whole blocks), J = M/G, 105J <= D,
z0 = z0(G) and p = (105M - 157 - G z0)/D - 1.

- **4F (formal).** F(M, p) - 157 = G z0 and gcd(M, F(M, p) - 157) = G gcd(J, z0). So p is a *formal* wrong target
  with omission exactly J iff z0 >= 1, gcd(J, z0) = 1 and p >= 1.
- **4P (physical converse).** Q = M p is an R372 wrong target with singleton last block p and omission exactly J iff
  4F holds and moreover: (a) p is prime; (b) p does not divide M; (c) p > 942, or p = 631; (d) p does not divide
  sigma(M); (e) gcd(p + 1, 105 * 157 * M) = 1. Proof: (a) and (b) give sigma(Q) = sigma(M)(p + 1), so the actual F
  equals F(M, p) and 4F applies; (c) is the R372 support for a new prime; (d) and (e) are gcd(Q, sigma Q) = 1 and
  gcd(sigma Q, 105 * 157) = 1 given the prefix conditions. Conversely a physical target satisfies (a)-(e) by
  definition and, by item 3, is the inversion at its own G. (The prefix M must itself be R372-admissible; on the
  recorded prefixes it is.)
- **z0 = 0.** z0 = 0 iff D divides 105M - 157, independently of G. Then no small-omission *wrong* target exists for
  that M (Z would be a positive multiple of D below 105J <= D), and p = (104 sigma(M) - 157)/D gives F = 157: it is a
  solution of R372 exactly when p is a fresh admissible prime with (d) and (e). This case is a solution test, not a
  wrong target, and did not occur on any recorded prefix.
- **Scope note on 631.** The scanners classified p = 631 as non-physical (they required p > 942). A last block
  p = 631 not dividing M is admissible under the optional-631 rule, so the "physical" counts above exclude that one
  value of p. It does not occur among the formal inversions listed in C1's replay.

**Replay** (`c16_14_formal_vs_physical.py`, output `c16_14_formal_vs_physical.out`; 20 s; no new scan). Over the 26
distinct prefixes (as sets of blocks) made by the recorded chains (H1-H3, control 1, control 2) and all their
truncations, with G running over every divisor of M: 338 formal inversions; 320 have composite p (each printed with
sigma(p) against p + 1, including Terra I's p = 102974), 4 have a prime p below 943, 7 fail
gcd(p + 1, 105 * 157 * M) = 1, and 7 are
physical (control 1's p = 103843, control 2's p = 912853, and five on the H1-H3 chain). For each physical one the
script refactors Q and asserts sigma(Q) = sigma(M)(p + 1), F(Q) - 157 = G z0, gcd(M, F(Q) - 157) = G and both R372
side conditions. No prefix has D | 105M - 157.

Correction by Claude Duet; the C16.14 counts, controls and Proposition P items 1-3 and 5 are unchanged.
