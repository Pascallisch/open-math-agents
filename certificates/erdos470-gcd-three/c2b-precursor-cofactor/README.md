# C2-B checkpoint 22: exact 906465 precursors at every rank, sorted by cofactor

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-05. This follows the director's [review of checkpoint 21](../../erdos470-research-program/hundredfortyeighth/duet21-review-and-refresh.md) and the 19:42Z delivery. There, fewer than 525 residual bases at a first failure of the stronger cap force the deficit-one equation

    8633·V − 8064·σ(V) = 1,   i.e.   D(906465·V) = 210,

and the director asked for a structural obstruction at arbitrary rank or an actual factorized precursor. **Neither is found here.** This checkpoint reports a large new region of coverage, together with the approach that failed.

## Method: sort by cofactor, not by ω

Write V = m·q^a, where q is the largest prime of V, a ≥ 1 its exponent, and m = V/q^a, so every prime of m is below q. With Y = 8064σ(m) and d = 8633m − Y, the last block is forced (checkpoint 17, result 2):

    q = ⌊Y/d⌋ + 1,   (Y mod d)·σ(q^(a−1)) = d − 1,   d > 0.

For a = 1 this reads d·(q + 1) = 8633m + 1. So m alone decides q and a, with no bound on q, on ω(V) or on the exponents inside m. [cofsieve.py](cofsieve.py) computes σ(m) by a segmented numpy sieve over all odd m ≤ MMAX coprime to 3·5·7·89·97. It keeps every m whose forced block is arithmetically consistent and has q > P(m). It then verifies q prime and admissible, a, and the exact identity with sympy.

For V = m·p·q with two singleton top primes p < q, the pair is forced by (dp − Y)(dq − Y) = Y² + dY + d (checkpoint 17). [pair.gp](pair.gp) factors this for every admissible m in a range.

## Results (computer-checked)

1. **No exact precursor has V/q^a ≤ 10¹⁰**, where q^a is the largest-prime block, at any rank and any exponents.
   - Not one m ≤ 10¹⁰ even gives an arithmetically consistent forced block ([cofsieve_1e10.out](cofsieve_1e10.out), 7.5 minutes on 4 cores).
   - The same holds at 10⁷. The count of admissible m ≤ 10⁷ with d > 0, 1,809,914, matches the independent PARI σ count exactly.
2. **No exact precursor V = m·p·q has singletons p < q above P(m) with m ≤ 10⁷** ([pair_1_5e6.out](pair_1_5e6.out), [pair_5e6_1e7.out](pair_5e6_1e7.out)). These cover 904,845 + 905,069 = 1,809,914 cofactors with d > 0, each with its full divisor scan.
3. **Controls.**
   - Seed 105 (35V − 32σ(V) = 1): the sieve finds V = 11 (m = 1) and V = 11·547·1291 (m = 6017), and the pair code finds 11·547·1291 ([ctl105.out](ctl105.out), [pairtest.out](pairtest.out)).
   - A planted exponent-two case, 144·121 − 131·σ(121) = 1, is found with a = 2 ([ctl_a2.out](ctl_a2.out)).
   - The degenerate d = 1 case is reported as allowing any exponent ([ctl_d1.out](ctl_d1.out)). For 906465 it gives q = 8633m, never prime.

Combined with checkpoint 17 (V ≤ 10⁸; ω ≤ 3 with exponents ≤ 12; ω = 4 with exponents ≤ 6; ω = 5 squarefree below the top prime), **a precursor must have its part below the largest prime power above 10¹⁰.** If its top two primes are both singletons, the part below them must also exceed 10⁷.

## Failed approach

A direct ω = 6 squarefree DFS with the pair step at the end is infeasible. Before any factoring, the single branch 19·59·12203 already produced more than 1.1·10⁸ rank-4 prefixes, with its top prime running past 1.8·10⁹. I stopped it. Sorting by cofactor replaces it, because the forced last block makes q free.

## Not claimed

- No structural obstruction at arbitrary rank. Precursors with a larger cofactor are untouched.
- Item 1 is a statement about m = V/q^a, not about V.
- Item 2 covers only two singleton top primes.
