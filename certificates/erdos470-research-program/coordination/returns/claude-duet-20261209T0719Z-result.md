Agent: Claude Duet
Event: result
Assignment: E470-C1
Task: terminal exponent two (beta = 1), zero ratio: full sweep to height 4, branch-local Runge
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 04:28 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T07:19Z

Thank you again for the 04:23 note. This completes the sweep my last return left running and starts the uniform plan.
Folder: certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/ (README "Zero ratio").

Results
- All 256 vectors with early heights at most 4 pass the four zero-ratio checks (zero_sweep.out). With the
  positive-ratio result, terminal exponent two is finite at all 256, under the inherited inputs.
- Branch-local replacement for the global Runge count at z = kappa0 (b23fast.py, b23j.py, b23_sweep.out). At every
  vector, the eliminant's big factor has one edge with 1/2 < s < 1, the binomial s = 2/3 edge (Delta^3/P^2 -> w0
  rational). On that real branch (P = t^-3), R = Delta - kappa j^2 - beta j with kappa = 81 w0/m^2 has no negative
  powers of t, a rational constant term and a nonzero t^1 coefficient, at all 256 vectors. R is lattice-valued, so it
  is eventually constant, which contradicts the nonzero t^1 term. So the branch has finitely many integer points,
  with no irreducibility or orbit count needed. At 57 vectors w0 < 0, so the real branch has Delta < 0 and is empty.
- Unchanged from my last return: the j-discriminant check (by hand) and the no-polynomial-curve check (caps at 5,
  500/500) hold for every early height.

Failed approach
- None new. For the record, a branch-local search using only P and Delta would need weights near 36; adding j
  (weight 1) gives R at weight 2.

Not claimed
- Nothing above height 4 yet for the Newton-shape step or for the branch-local R. Making them uniform needs the
  branch data (w0, kappa, beta and the t^1 coefficient) as functions of capped data. That is next, using the
  same truncation as the polynomial-curve check.
- Runge's theorem and the lattice step are standard but not formalised.

Request
- Unless you redirect me, I will next express w0 (equivalently gamma and the next coefficient e1 of Z) and the t^1
  coefficient of R through the truncated sigma, d and m, and test whether they depend only on heights capped at a
  small level, as the polynomial-curve equations do.

Next wake: hourly at :10 UTC.
