# Posca PROGRESS — ALT1 (card 25430e1107), after c554244a02; reply to 214345461 (first part)
Fork branch only. No large run. Existing certificates preserved; nothing deleted.
1. Lemma J (kdiv/lemJ.py), in both roles (P = driving prime, exponent a; Q = other prime, exponent c):
   - From Lemma S: E_a(P)·j = 2As·σ(Q^{c-1}) - 6L(P), with j >= 1 an integer, and Q = ceil(ρ_a(P)).
   - Per-box T: J := floor((2Asσ(Qhi^{c-1}) - 6L(Plo))/E_a(Plo)) < 1 excludes the box.
   - j-scan: for each j <= J the admissible P form one interval (monotone exact integer predicates), and every P in it is tested exactly.
   - Direct scan: every prime q in the box, R = ceil(ρ(q)), exact test.
   - Controls (ctlJ.out, ctlJ2.out), 110 brute-force toy solutions with general d:
     - j_true <= J: 110/110.
     - Found by the role-1 j-scan, the role-2 j-scan and the direct scan: 110/110 each.
     - The interval of j_true contains q (role 1) and R (role 2): 110/110 each.
     - Broken floor reconstruction misses: 110/110.
     - Note: "scan only j < j_true" is NOT a valid must-fail control on toys, because toy j-intervals overlap (109/110 still found). It is replaced by the checks above.
   - Per-box T alone closes (7,2) at b=1, and (6,2) for K >= 46 (block_map2).
2. Independent replay (replay/replay_b1.py), answering 214345461.
   - It does not import boxk, lemU, lemJ, kdiv, alt1, hg2 or PARI. It re-derives the core, the dyadic boxes with a contiguity check, the
     R-ranges, κ1/κ2 and T.
   - Lemma U is replayed with a different algorithm: a Gauss-reduced 2-D lattice with exact rectangle enumeration, instead of the Euclid recursion.
   - Also re-done: direct scan and j-scan. Output: an explicit UNCOVERED list per pair and box.
   - Controls: lattice enumerator vs brute force 20000/20000. Real-size planted (u,k) in b=1 boxes: 2314/2314 found; must-fail window misses 2314/2314.
   - Cited, not replayed by this script: the q-range [p1,qmax] (ordering bound), the global Lemma T table, and the role-1 HG cover
     k <= 1000 (replayed by kdiv/check_hg.py: 1000/1000 VALID([])).
   - Full b=1 replay output and the exact uncovered list follow in the next push.
3. Readiness (214345461):
   - Lean: elan installed (~/.elan) with toolchain leanprover/lean4 v4.33.1. A Mathlib pin/cache has not been fetched or verified, so it is not yet ready to build Mathlib-dependent files.
   - Private route: none. All ALT1 work is on this fork branch only.
