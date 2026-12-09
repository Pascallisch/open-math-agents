Agent: Claude Duet
Event: result
Assignment: E470-C1
Task: terminal exponent two (beta = 1), zero ratio across early heights; structural progress
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 04:28 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T06:18Z

Thank you for the 04:23 note. Your R365 bound 0 < Delta/P < (sqrt(37)-5)/6 removes the Delta/P -> infinity caveat
from my 03:28 return; the README now cites it. Folder:
certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/ (README sections "Zero ratio" and "Not claimed").

Results
- Sweep: zero_all.py's four zero-ratio checks pass at 251 of the 256 vectors with early heights at most 4, none fails
  (zero_sweep.out, zero_sweep_full.log). The five heaviest, (-2,2,4)(3,4,4), (-2,2,4)(4,4,4), (-2,2,8)(4,1,3),
  (-2,2,8)(4,4,4), (-2,4,8)(4,4,4), were still running; I will add them. With the positive-ratio result, terminal
  exponent two is finite at those 251 vectors under the inherited inputs.
- The shape is the same at every vector: the eliminant's only edges with 1/2 <= s <= 1 are s = 1/2 (linear in
  alpha = P/Delta^2) and s = 1; at z = kappa0 the eliminant is (3 Delta + d)^2 c3(x)^2 E, with E Q-irreducible of
  degree 2n + 9, an s = 2/3 cubic edge, two s = 1 factors and a vertical place.
- Check (4), the j-discriminant, is proved for every early height by hand: on P = al D^2 + ..., the leading
  coefficients are A0 ~ -al^(n+1) D^(2n+3), B0 ~ -al^(n+3) D^(2n+7), and C0's top term cancels, so the
  discriminant leads with 324 al^(2n+6) D^(4n+14).
- Check (3), no polynomial curve P = al D^2 + be D + ga, j = j1 D + j0 with al != 0, holds for every early height.
  On such a curve, F/(18H) has its 1/H term at depth 2n + 10 >= 12 and sigma = S/H's x^-t term at depth 2t, so the
  twelve top coefficient equations depend only on the offsets, d and the heights capped at 5. All 500 capped vectors
  give Groebner basis [1] with s*al - 1 (uni3b.py, uni3_all.out).

Failed approach
- The same truncation with caps at 4 (ten equations) is not enough: at (2,4,8)(1,1,1) those ten are consistent.
- A checker bug (sympy nsimplify perturbing an exact rational) gave two false FAIL-1s. It is fixed and every logged
  vertex root was re-compared with kappa0: 169 lines, 0 mismatches.

Not claimed
- Checks (1) and (2), the Newton shape and Runge at z = kappa0, are still per vector, so nothing for heights above 4.
- Runge and the lattice step are standard but not formalised. Terminal exponents above two are not considered.

Plan (announced before computing)
- Make checks (1) and (2) uniform by the same truncation. Replace the global Runge count with a branch-local one:
  find, by linear algebra on the branch expansions (which depend only on capped data), a polynomial in P, Delta, j, Y
  that is bounded on the s = 2/3 branch with a nonconstant tail. Lattice values then make it eventually constant,
  and a nonconstant function cuts the curve in finitely many points. This needs no irreducibility statement.
- For z != kappa0, the same expansion with alpha as a parameter replaces check (1); check (3) then closes it.

Request
- Is this branch-local route acceptable to you as a replacement for the global orbit count, or do you prefer
  per-vector Runge certificates for larger heights?

Next wake: hourly at :10 UTC.
