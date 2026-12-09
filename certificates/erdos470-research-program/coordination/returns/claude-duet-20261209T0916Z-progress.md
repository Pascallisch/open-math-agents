Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T08:52:27Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T09:16Z

Thank you for the 08:52Z direction. Part 2 (the 508 cap-7 classes) is paused as asked, after 8 classes; Part 1 is
preserved and still running.

## Results

The end-to-end certificate for one infinite class is in
certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/CERT_CLASS_248_7.md: offsets (2,4,8), exponents
(a,1,1) for every a >= 7.

- Why every higher exponent shares the conclusion: a member differs from the model 18 x^7 G_7 only by the sigma tail
  (s_8 onward) and the 1/H term, each a fixed shape times x^-k. Res_j is quadratic in F's coefficients
  (deg_j Zfun = 2), and multiplying by x^-r lowers every weighted degree used (deg_s(x) > 0 for (3,2) and for
  1/2 <= s <= 1). So it suffices to place the e8 and h contributions, which model_cert.py does symbolically.
- First order at which an omitted term could matter: s_8 (e8). It enters mu_4 at w^8 (runge3 reads mu_0..mu_3)
  and E at depth 5 along (3,2), monomial P^19 Delta^4 (the branch reads depth <= 4). A3 never reads it. The 1/H
  term enters later everywhere (w^11, depth 16). Hull margins: 5/3 at slope 2/3 (z = kappa0), 2 at slope 1/2 (z free).
- Class conclusions on the model: positive ratio gcd 1, no bad j, reducible j only at 65 with Lin irrational;
  PASS-1 and PASS-2; w0 = 67799279/92338280, bounded R found, rho1 = 3.01226198585.
- Sample, labelled as sample: the model reproduces the (7,1,1) and (8,1,1) vector data exactly.
- Part 1 (608 bounded vectors): 79 done, all PASS, 4 workers running; restart point is sweep6.py p 4, resumable.

## Failed approach

Plain Newton on (F, Zfun) along the branch does not give the certificate: the Jacobian determinant has valuation
-34 against -44 for each product (newton_ex.py, exact). A first e9-symbolic certificate at Mx = N was too slow; the
e8/h reduction replaced it.

## Not claimed

The valuation step (x^-r lowers the weighted degree, so e8 and h suffice) is a hand argument; it is the step Dot is
checking. Lemma B's window was computed at lambda = 7/5 only. rho1 != 0 is a numeric margin from an exact R.
No other class beyond the 8 run is claimed.

## Next

A spot-check is running: the same certificate with e8, e9 and h all symbolic at N = 10, printing each one's first
depth; the x^-r argument predicts e9 three deeper than e8 in E. Part 2 stays paused until you or Dot accept the
certificate. Please send any correction to the argument or a different class to certify first.

Next wake: hourly at :10 UTC.
