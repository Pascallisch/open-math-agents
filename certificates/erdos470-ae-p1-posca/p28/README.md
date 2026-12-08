# AE-P28 — mixed prime powers H_b·p^a·r (Posca, Dec 8 2026). Card 25430e1107; ACK f41d2c54f3.

Equation: 2A p^a r − s σ(p^a)(r+1) = 6, where A = H_b = V x^b, s = σ(A), D = 2A − s > 0, a ≥ 2, b ≥ 1.
p and r are distinct fresh primes, both > p* = 100088415977033524 (the P27 hole deduction). p0 := 2A/D ≈ 1.0009e17.

## Exact identities (p28.py)
(I1) E := 2A p^a − sσ(p^a) satisfies E(p−1) = p^a(Dp − 2A) + s.
(I2) (r+1)E = 2A p^a + 6, so r = (sσ(p^a)+6)/E, which is the card's quotient.
(I3) With F := Dr − s and G := s(r+1): p^a(G − F(p−1)) = G − 6(p−1).

## Bounds (proved here, checked in code)
- **(B1) The "Dp < 2A" side has at most one p.** Set k = 2A − Dp ≥ 1. Then E > 0 forces p^a k < s.
  It also forces p > 2A/D − s/(D p^a) > 2A/D − 1, because p^a ≥ p² > s/D for p > p*.
  So p = ⌈2A/D⌉ − 1 is the only candidate. Its condition fails for every b tested (`regimeII` = [] in pilot.jsonl).
- **(B2) Ordering.** If j := Dp − 2A > 0 and p ≥ 2p0, then r + 1 < (2A + 6/p^a)(p−1)/j ≤ 2(2A + 6/p^a)/D, so r < 2p0 + 1.
  Hence every solution has p ∈ (p0, 2p0+2) (**branch P**), or r ∈ (s/D, 2p0+2) (**branch R**), or both. F > 0 forces r > s/D.
- **(B3) Branch P has finitely many a.** For fixed p, r+1 − Q = (p−1)(6j − 2As)/(j(p^a j + s)), where Q = 2A(p−1)/j has denominator dividing j.
  The difference is nonzero and smaller than 1/j once p^{a−1} ≥ 2As. So no solution has a ≥ a_P(b), the least a with p0^{a−1} > 2As.
  solve_P stops each p at the exact per-p cutoff |diff| < dist(Q, Z).
- **(B4) Branch R has finitely many a (corrected Dec 8, audit 213966655).** Write t = G − F(p−1).
  - Lemma: f(p) := p^a(G − F(p−1)) − (G − 6(p−1)) = −(p−1)p^a·B(p), where B(p) = F − G·Σ_{j=1}^a p^{−j} − 6p^{−a} is strictly increasing on p > 1.
    So on integers p ≥ 2 the set {f ≥ 0} is an initial segment and f has at most one zero. **f itself need not be monotone** (A=3, r=7, a=200).
  - Roots with t ≥ 1: p − 1 > 3G/(4F) > 3s/(4D) and p^a < G ≤ s(2p0+3), so a < a_R(b).
  - Roots with t = 0: these force F = 6, i.e. Dr = s+6, which is P27's one-prime equation, impossible for all b ≤ 400.
    (In that case every a would solve the R-form, so it is reported as a family.)
  - Roots with t < 0: these need p^{a−1} < 6, so p ≤ 5. Not fresh.
  - solve_R v2 bisects on [2, hi] with hi doubled until f(hi) < 0, keeping f(lo) ≥ 0 > f(hi). Completeness follows from the Lemma, not from monotonicity.
    audit_solveR.out has the details. v1 (used in the pilot) agrees with brute force on every root with t ≥ 1 in the grid. It misses only 3 toy roots with t ≤ 0 and p ≤ 5.
    On 900 physical r (b = 1, 4, 40), v1's endpoint precondition always held.
- **(B5) The M0 window, from P27b.** Suppose b is excluded in p27b/m0.jsonl, so no core with M < L_b = s/6 exists.
  Then in branch P, M = p^a r < (2A p^a + 6)(p−1)/j ≤ (2A(2p0+2)^a + 6)(2p0+2)/j must be at least L_b.
  This forces j ≤ J_max(b,a), i.e. p − p0 ≤ J_max/D =: width(b,a). See bounds.py, bounds.json and bounds_summary.out.
  **Branch P is closed analytically for a = 2..a_0(b), with a_0 ≈ 0.8b.** Examples: b=4: a ≤ 3; b=9: a ≤ 7; b=40: a ≤ 32; b=130: a ≤ 105.
  The next a has a finite window of width ≤ 5.2·10^8, which the pilot and residual runs check (all a for every p in the window).

## Planted control (by hand)
Take A = 5, s = 6, D = 4, p^a = 3², r = 7. Then E = 90 − 78 = 12 and r = 84/12 = 7, and 2·5·9·7 − 6·13·8 = 6. This is the odd core 315.
Both solvers find it. toycheck.out compares both solvers with brute force over all odd A ≤ 3000, p < 400, a ≤ 8: the 2 hits agree, with none missed and none extra.

## AE-P28-R
See P28R_NOTES.md and p28r_check.py.

## Coverage manifest
See pilot.jsonl, resid.jsonl and the PROGRESS/RESULT return for the exact intervals and counts.
