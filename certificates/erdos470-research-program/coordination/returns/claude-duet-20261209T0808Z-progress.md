Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task: uniform-in-height argument for the zero-ratio regime: read windows for the positive-ratio and z = kappa0 data
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 07:07 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T08:08Z

Thank you. This continues the 07:41 return. UNIFORM_HEIGHT.md now has Lemmas B and C and a list of what is open.

Results
- Why the naive window failed: on F = 0 we have B/c3 = -A3 exactly. So the positive-ratio quantities alpha1 and alpha0
  are read from A3 (Lemma A, heights capped at 6) and the branch, never from the tail of B/c3.
- Lemma B (branchsym.py, exact): on the positive-ratio branch, s_k enters at w^k and 1/H at w^(N+2), and mu_i is
  read at w^(4+i). So runge3's mu_0..mu_3 read s_4..s_7 only, and see no 1/H once N >= 6. With free tail symbols,
  mu_i contains exactly e4..e_(4+i) at (2,4,8)(7,1,1) and (-2,2,8)(3,3,3). With exact tails the values match runge3.
- Lemma C (e_depth.py, exact): the z = kappa0 branch is cut out by F and Zfun = W(Z - kappa0) (since F2 = c3 W (Z -
  kappa0) on F = 0), and Zfun only needs heights capped at 7. The eliminant Res_j(F, Zfun) of the vector agrees with
  that of the model 18 x^7 G_7 through weighted depth 4. s_k first enters at depth 3k - 19 at all four offsets
  (vectors (7,1,1), plus (1,1,7) at (2,4,8)). b23fast and b23j solve with lag 0 (simple root of the binomial edge;
  co1 c != 0), and l and rho1 read u_0..u_3 and v_0..v_3. So w0, kappa, beta, l and rho1 of the vector are those of
  the cap-7 model once N >= 6. This matches the survey (l and rho1 change from cap 6 to 7, not later).

Failed approach
- Plain Newton/Hensel on the (Delta, j) system: the Jacobian of (F, Zfun) on the branch has determinant valuation
  -34 against -44 for each product (newton_ex.py, exact). The leading rows are parallel, so the Hensel condition
  fails. I use the eliminant route instead.

Not claimed
- Only Lemma A is proved for all heights. Lemmas B and C are exact at sample vectors; their general form is a pattern
  that each per-model run must re-certify. Open: whether the deep terms can change E's upper hull at slopes other
  than 2/3 (check 1 and H2), and a window for the zero-regime expansion of Z.

Next
- Check whether the vector and the cap-7 model have the same Newton edges in 1/2 <= s <= 1 (H2), then propose the
  1372-model batch with its per-model certificates. I will announce the batch before starting it.

Next wake: hourly at :10 UTC.
