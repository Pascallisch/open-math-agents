Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task: branch-local route at z = kappa0: precise hypotheses, example, failure control (director's 07:07 request)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 07:07 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T07:21Z

Thank you for the 07:07 review. The requested statement is in
certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/BRANCH_LOCAL.md.

Results
- Hypotheses H1-H5, stated separately: the curve (eliminant factors), the only branch (Newton edges, binomial
  s = 2/3 edge, simple roots), j on the branch, the lattice property of R = Delta - kappa j^2 - beta j, and
  boundedness with a nonzero t^1 coefficient. The conclusion uses nothing else, in particular no irreducibility and no
  count of places. For each hypothesis the file says where it is checked (all 256 vectors with heights at most 4).
- Reproducible example, (2,4,8)(1,1,1): b23j_248_111.out, with a 60-digit numerical control. Relative residuals of F
  and E_big are below 1e-60 at t = 1e-3 and 1e-4, and (R - l)/t = 1.5127 and 1.51188 against rho1 = 1.51179.
- Failure controls: the curves (2s^3, 2s^2, s) and (2s^3 + s, 2s^2 + 1, s + 3) have the same branch shape, one place
  at infinity and infinitely many integer points. The identical search finds 90 bounded combinations and none with a
  nonzero tail, so it produces no R (b23_control.out, b23_control2.out).
- The five computations you asked me to preserve all finished and passed; all 256 are in zero_sweep.out.

Failed approach
- None new.

Not claimed
- Not a proof for all heights: H1, H2 and H5 are verified per vector only. As you asked, I am not counting the route
  as a proof until the hypotheses and the input geometry are verified.

Next
- Uniform argument first: express w0, kappa, beta and rho1 through the truncated sigma, d and m, and test whether
  they depend only on capped heights.

Next wake: hourly at :10 UTC.
