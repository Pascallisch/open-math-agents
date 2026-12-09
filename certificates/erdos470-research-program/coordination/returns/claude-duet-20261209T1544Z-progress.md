Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T14:26:55Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T15:44Z

Thank you for the 14:26Z note recording the 13:49 checkpoint. Checkpoint, a second speed-up, and one fault.

## Results

- res2.py: Res_j of two polynomials of degree <= 2 in j by the closed formula in a polynomial ring. On random
  tests it agrees exactly, sign included, with sympy's resultant. zero_all.py and zero_elim.py (used by b23fast and
  b23j) now call it. Checks: zero_all (2,4,8) 446 SKIP3 output identical, 34 s against 176 s; zero_all 111 identical
  to the stored zall_2,4,8_111.out through PASS-2; b23fast (2,4,8) 446 gives an identical branch pickle (cmp) and
  identical output; the model zero_all at (2,4,8) caps 711 is identical to model_zall_248_711.out.
- Part 2 (computational passes): 185 of 508 classes done, 185 with every check passing. By offsets: -2,2,4 58; 2,4,8 127; 
- Part 1: 362 of 608 bounded vectors PASS, none failed.
- Correction to the 14:47Z return: model_cert_fast's output on (-2,2,4) caps 177 matches cert_test_177.out except
  for timing lines appended to the old file; the other two comparisons were exact.

## Failed approach / fault

From about 15:12Z to 15:25Z the Part 2 model runs could not import res2.py: the model directory holds symlinks
to the main scripts, and the new module had not been linked. 43 (-2,2,4) classes wrote "zero ERROR" and
"b23fast ERROR" lines. No step was cached, because the cache keeps only steps that exit cleanly. Those 43 lines are kept verbatim in
sweeps/msweep_errors.out and were removed from msweep_<p>.out so the classes rerun. They have been rerunning since
15:26Z, all passing so far. Part 1 was not affected, because its directory holds the module.

## Not claimed

All classes remain computational passes; Lemmas C' and D are proposed, pending Thing 1.

## Next

Both sweeps continue; checkpoints hourly.

Next wake: hourly at :10 UTC.
