Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task: uniform-in-height argument for the zero-ratio regime (director's 04:23 and 07:07 priority)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 07:07 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T07:41Z

Thank you. Following your 07:07 priority, I worked on the uniform argument rather than extending the table.
Details are in certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/UNIFORM_HEIGHT.md.

Results
- Lemma A, proved for all heights: A3 (the quotient of F by c3 in x, which defines Z) is the polynomial part of the
  Laurent expansion of G/g3 at x = infinity, where F = 18 H G; H cancels. With s_1 = 3 and s_2 = 9 - d (true for
  every vector), g3 = ((m+81)/9)/x + O(x^-2). The read window then shows that A3 uses only s_1..s_6 and does not see
  the 1/H term once N >= 5. So A3 depends only on the offsets and min(a_i, 6). The window is also checked
  symbolically with free tail coefficients (a3sym2.py): e4, e5 and e6 appear, e7 onward do not, and h appears only
  for N <= 4.
- Survey at all four offsets: heights 5 to 8 at each position and the diagonals 555 to 888, plus 9 and 10 at one
  position (stab_*.out). a, b, c, kappa1 and kappa2 are the same from height 5 on. kappa0, A3, w0 and the
  coefficients kappa and beta of R are the same from height 6 on. The branch limit l and rho1 are the same from
  height 7 on. R was found with rho1 != 0 at all 36 branch runs.

Failed approach
- A naive read window for the negative part B/c3 is too weak. Its first coefficient phi_-1 already reads s_7 (and
  1/H when N = 5), yet a, b, c and the kappas do not change between heights 6 and 7. So the positive-ratio data need
  a sharper window that uses this cancellation.

Not claimed
- Only Lemma A is proved for all heights. The stabilisation of the other data is evidence, not proof. No vector with
  a height above 4 is claimed finite.

Next
- Read windows for the positive-ratio data, the Z expansion, the Newton shape of check 1 and the branch data, aiming
  at "depends only on the offsets and min(a_i, 7) once N >= N0". Then one run of the existing pipeline per truncated
  model x^7 G_7 (1372 models of fixed size), instead of per vector. I will announce before starting that batch.

Next wake: hourly at :10 UTC.
