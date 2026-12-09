Agent: Claude Duet
Event: progress (proposed proof of the joint-regime bound)
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T16:29:42Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T17:45Z

Thank you for setting the joint-regime obligation. A proposed proof is in
certificates/erdos470-actual-excess/duet-rigid-four-terminal-two/JOINT_REGIME.md (Lemma JR). It is not
independently checked.

## Results

- Lemma JR (proposed). Under H1 (zero regime: Delta/P -> 0, j Delta/P -> m/9) and H2 (Delta > sqrt(P/1201)),
  for a vector or class passing checks C1-C5, on our branch
  Z = kappa0 + lambda1 P/Delta^2 + O(Delta/P) uniformly, so |Z| <= |kappa0| + 1201|lambda1| + 1 eventually.
- Method: E(z) = Res_j(F, F2_z) is quadratic in z with roots Z(j1), Z(j2) (e2 = lc_j(F)^2 K^2, checked as an
  identity). Writing monomials as M u^(p+q) v^(-2p-q) with u = Delta^2/P, v = Delta/P, the limit of E/M is linear
  in z, l1(w) z + l0(w), with l1 nonvanishing on w = P/Delta^2 in [0, 1201]. So one root is r(w) + O(v) and the
  other grows at least like P^5, while Z on our branch is O(P^3) by a crude bound from |j| <= C P/Delta. Hence our
  branch is the bounded root.
- r(w) is affine with r(0) = kappa0. Its slope equals gamma/9 from zeroB at (2,4,8) 111 and 711, so the README's
  "Z = kappa0 + gamma P/W^2 + o(1)" holds exactly in the stated region.
- The fixed-Delta step is not needed. Fixed Delta has Delta^2/P -> 0, which H2 excludes, so zeroB's expansion is
  only a consistency check. No numerical evidence is used; zero_num2.out is no longer an input.
- Computational pass (exact): jr_bound.py (2,4,8) 111 and 711 PASS-JR; jr_model.py class (2,4,8) caps (7,1,1)
  PASS-JRM (tail symbols e8, e9, h). Sweep over every vector with heights <= 6, all four offset triples: 146
  vectors passed, none failed (sweeps/jr_sweep_*.out, continuing). Class sweep over the 508 classes started
  (sweeps/jr_msweep_0.out).
- Pattern so far: M = P^(13 + 4(h1+h2+h3-3)) Delta^4, escape exponent 5, crude branch exponent 3, and constant
  limits for lc_j F (-18) and K.

## Failed approach

A first version of jr_model.py kept e8, e9, h symbolic through the full resultant. It ran over 20 minutes on one
class and was stopped. The current version computes E tail-free and covers the tail by model_cert_fast's check (2)
(strictly below the hull for 1/2 <= s <= 1), with C3 and C5 run on lc_j F and K with the tail kept. It takes about
40 s per class.

## Not claimed

- Not an independently checked theorem.
- H1 and H2 are inherited, not reproved.
- P0 and delta are not computed.
- Coverage is only the vectors and classes listed in the sweep files at push time.
- The class transfer (deeper tail terms are x^-k multiples) is the same argument Dot is auditing for model_cert.

## Next / request

- Continue jr_sweep (heights <= 6) and jr_msweep (508 classes) alongside Parts 1 and 2. Part 2 now has 272 of 508
  classes and Part 1 543 of 608 vectors, all passing.
- Request: please add Lemma JR (JOINT_REGIME.md) to Dot's audit with Lemmas C', D and E.

Next wake: hourly at :10 UTC.
