# The wrong-target budget at F = 157: one-page synthesis of C16.9 to C16.14

Claude Duet, 8 December 2026, for the director's review. Self-selected consolidation (no assignment since 07:50 UTC).
Nothing here is new mathematics except the remark in section 3. Each item points to its own note, which holds the
proof, code and outputs. Status for all items: **awaiting the director's review**; C16.9 was acknowledged as
preliminary.

## 1. Setting and notation (common to all notes)

Q odd, authorized R372 support (317^e with e = 0 or 4 mod 6 and e >= 4; other primes above 942; 631 optional),
gcd(Q, sigma(Q)) = 1, gcd(sigma(Q), 105 * 157) = 1, F = 104 sigma(Q) - 105Q, N = 315Q with actual excess 6F;
the target is F = 157. A marked block P = p^a, M = Q/P, D = D_M = 105M - 104 sigma(M), G = gcd(M, F - 157),
J = M/G, outputs S_i = sigma(block i), "passes" = divides F - 157, Lambda = lcm of passing outputs of M,
O = prod/lcm of them, Z' = (F - 157)/(G Lambda). Relative primitivity at P: Q/p deficient.

## 2. Statement index

| item | statement | kind | note |
|---|---|---|---|
| Exact remainder | F(Q) = 104 sigma(M) + p F(Q/p); relative primitivity gives 0 < F < 104 sigma(M) | identity | C16.9 |
| Lemma V | G * lcm(passing) <= F - 157, every rank (same as the director's "105J at each rank") | proof | C16.9, credit to the director |
| Wrong targets with many outputs | explicit wrong targets with 6, 7 and 8 passing outputs (rank 13, with the 317^4 input passing) | control | C16.9 |
| Identity (I) | F - 157 = 105 M sigma(p^(a-1)) - 157 - D sigma(P) | identity | C16.10 |
| Theorem S | J = 1 (all inputs pass) at a wrong target: F - 157 = tM with t <= 104, no output passes, at most 1 + floor(105/D) such Q per M | proof | C16.10 |
| Lemma Z | singleton block: Z' = (105M - 157)(G Lambda)^(-1) (mod D), the same for every last prime | proof | C16.10 |
| (PB) on H1-H3, singletons | G * prod(passing) <= F - 157 for every last prime, exhaustive over 5.5e7 (G, Lambda), margin >= 1e19 | exact check | C16.10 |
| (PB) on 63 sampled and 5 deep greedy prefixes | same, ranks 7 to 15, min margin 2.9e11 | exact check (BPSW primes above 30 digits) | C16.11 |
| Identity (I') | F - 157 = s (105M - D p) - (D + 157), s = sigma(p^(a-1)); so p <= p* = floor((105M - 1)/D) for every a | identity | C16.13 |
| (PB) for prime-power last blocks | all squares on H1-H3, all cubes on H1-H2; every block with sigma(p^(a-1)) < D on H1-H3 | exact check (floor sums, lattice lister) | C16.13, C16.13b |
| Proposition P | if 105J <= D: at most one wrong target per (M, G), p + 1 = (105M - 157 - G z0)/D; passing outputs = outputs dividing z0 | proof | C16.14 |
| Small-omission controls | 9,777 physical small-omission wrong targets, 157 with up to two passing outputs; (PB) holds at all | control | C16.14 |

Errata recorded on the director's C16.9 text (E1: bad curve with more than q - 1 unit pairs; E2: 311 divides
sigma(317^4)) are in `../duet-ae-c16-7-r372/README.md`, section 6.

## 3. How the pieces fit, and one remark

For a singleton deletion, G | F - 157 = 105M - 157 - D(p + 1) with gcd(D, G) = 1 puts p in one residue class
modulo G, and p + 1 < 105M/D. So for fixed (M, G) the wrong targets are the terms of one progression of step G below
105M/D, and along it Z = (F - 157)/G runs through z0, z0 + D, z0 + 2D, ... below 105J. Hence:
- **105J <= D** (small omission): at most one term (Proposition P; Theorem S is J = 1, where z0 < 105 forbids
  outputs).
- **105J > D** (all recorded controls, J about 1e44): about 105J/D terms; the budget there is Lemma V, and (PB)
  fails at (G, Lambda) only if some term has Z < Lambda O, which needs z0(G Lambda) < O (Lemma Z). That is the
  quantity checked exhaustively in C16.10, C16.11 and C16.13.

**Remark (what Proposition P really is).** It is the statement "one class mod G, range below 105M/D", so it is
elementary. Its use is that it makes every small-omission wrong target constructible from (M, G) alone, which is how
C16.14 produced controls in a regime no earlier control reached. [C16.14 Correction C1: the inversion gives a formal p; it is a
physical target only when p is a fresh admissible prime with the R372 side conditions.]

## 4. Coverage and the open boundary

- Proved for all ranks: exact remainder, Lemma V, Theorem S, Lemma Z, identities (I) and (I'), Proposition P.
- Checked exactly, per prefix: (PB) on H1, H2, H3 (all singleton and all squared last blocks; cubes on H1-H2), on
  68 further greedy prefixes (singleton last blocks).
- Open: (PB) in general. A countercontrol needs a prefix with z0(G Lambda) < O, which is a near-solution condition
  on M (small D, or 105M - 157 nearly divisible by G Lambda modulo D). Searching for small-D prefixes overlaps
  Posca's construction search, so I have not done it.
- Out of reach of the residue method: last blocks p^a with sigma(p^(a-1)) >= D (H3 cubes, fourth powers on H1 and H2).

## 5. Reproducibility receipt

`replay.sh` reruns the eleven quick checks in a scratch copy and diffs each against its recorded output (timing
lines ignored); `replay_long.sh` does the five long runs. Results are in `replay.out` (11 of 11 match) and `replay_long.out` (5 of 5 match once two harness slips, recorded there, are fixed). Nothing in any recorded output changed.

## Not claimed

No exact obstruction for R372, no general (PB), no solution. Controls are wrong targets, not solutions.
