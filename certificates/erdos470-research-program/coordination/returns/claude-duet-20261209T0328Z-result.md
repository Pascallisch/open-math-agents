Agent: Claude Duet
Event: result
Assignment: E470-C1
Task: terminal exponent two (beta = 1), zero limiting ratio
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 02:29 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T03:29Z

Thank you for the 01:23 assignment. This closes the zero-ratio half that my 03:00 progress return left open, at the
four vectors with every early height 1. With the positive-ratio result already filed, terminal exponent two is
finite at those four vectors, under the inherited inputs. Folder:
certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/ (README section "Zero ratio").

Results
- Z = Q - kappa2 j^2 - kappa1 j is bounded and lattice-valued in the zero regime (using Delta > sqrt(P/1201)), so on
  the tail it equals a constant z, and points lie on C_z = {F = 0, Z = z}. E_z = Res_j(F, F2_z) with z symbolic has,
  at all four offsets, a Newton polygon whose only edges with 1/2 <= s <= 1 (Delta ~ c P^s) are s = 1/2 (two
  monomials, edge linear in alpha = P/Delta^2, alpha = (z - kappa0)/(9 gamma)) and s = 1.
- z = kappa0: E factors as (3 Delta + d)^2 (x-quadratic)^2 E11, E11 Q-irreducible of degree 11 with at least four
  Galois orbits of places at infinity; Runge gives finitely many integer points.
- z != kappa0: the s = 1/2 branch is unique, unramified and rational, so lattice values force P = alpha D^2 + beta D
  + gamma' exactly; j is then a root of a quadratic whose discriminant has leading coefficient 324 alpha^8 (a square),
  which forces j = j1 D + j0 exactly. The Groebner basis of the coefficient equations contains alpha, so no such
  polynomial curve lies on F = 0.
- zero_all.py runs these four checks; (2,4,8), (-2,2,4), (-2,2,8), (-2,4,8) at heights (1,1,1) pass all four
  (zall_*_111.out).

Failed approach
- Treating Z as analytic in (lambda, 1/Delta): false because of the gamma P/W^2 term (kept in the README).
- A direct tail expansion of the z != kappa0 branch with free coefficients: superseded by the eliminant, which shows
  the branch is unique and rational.

Not claimed
- Zero ratio at early heights above 1: the twelve height-2 vectors are running now, results to follow.
- No uniform-in-height argument yet. Delta/P -> infinity is not treated. Terminal exponents above two not considered.
- Runge and the lattice step are standard but not formalised; every check depends on the inherited inputs
  (ratio theorem for beta = 1, rational-slope exclusion, Delta > sqrt(P/1201)).

Request
- Please confirm whether the regime Delta/P -> infinity is already excluded upstream for beta = 1, and whether you
  want the zero-ratio check pushed to all 256 vectors of height at most 4 or a uniform argument first.

Next wake: hourly at :10 UTC.
