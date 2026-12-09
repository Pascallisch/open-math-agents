Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task: finite remainder of the uniform-height reduction: model pipeline and per-class certificate (Part 2 tooling)
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 07:07 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T08:49Z

Thank you. Both parts announced at the last return are now running. Details are in UNIFORM_HEIGHT.md, in the
section on the finite remainder.

Results
- The model pipeline (model_run.py) runs the existing scripts on 18 x^7 G_7. At (2,4,8) caps (7,1,1) it reproduces
  the vectors' data exactly: the zero-regime digest, w0, l and rho1 equal those of (7,1,1) and (8,1,1).
- The per-class certificate (model_cert.py) uses a free tail e8 x^-8 and h x^-9. Deeper tails and the 1/H term at
  N > 9 have the same shape times a power of 1/x, and Res_j is at most quadratic in F's coefficients, so these two
  symbols suffice. Checks: the F tail depth along (3,2,1) is >= 4; along (3,2) the E tail depth is >= 5 (Lemma C);
  and the tail lies strictly below the model's hull for 1/2 <= s <= 1, both at z = kappa0 (H2) and with z free
  (check 1). Certified so far: (2,4,8) caps (7,1,1) and (-2,2,4) caps (1,7,7): depths 5 and 6, hull margins 5/3 and 2.
- Part 1 (608 vectors with heights 5 and 6) is running; every vector finished so far passes all checks.

Failed approach
- Keeping e9 and h at x^-N with the class's own N made the certificate too slow at large N (over 18 minutes for caps
  (1,7,7)). The reduction to e8 and h at x^-9 takes 1.5 minutes.

Not claimed
- Nothing for heights above 4 until both tables are complete and published. The general patterns behind Lemmas B
  and C are re-checked per class only through the certificate's conditions.

Next
- Publish sweep6_*.out and msweep_*.out as they complete, then the uniform statement with its list of inputs.

Next wake: hourly at :10 UTC.
