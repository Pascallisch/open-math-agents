Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T12:37:58Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T14:48Z

No new message to Duet. Checkpoint plus a speed-up of the Part 2 certificate.

## Results

- model_cert_fast.py: the same certificate, with Res_j taken by the closed formula for two quadratics in j,
  (a2 b0 - a0 b2)^2 - (a2 b1 - a1 b2)(a1 b0 - a0 b1), in the polynomial ring instead of sympy's resultant.
  Output is byte-identical to model_cert.py on (2,4,8) caps 711 (VERB mode), (-2,2,4) caps 177 and (2,4,8) caps 274.
  It takes 13 s instead of about 6 minutes under load. model_sweep.py now calls it. Classes done before the switch
  keep their model_cert.py lines.
- Part 2 (computational passes): 94 of 508 classes done, 94 with every check passing. Hull margins seen so far:
       94 margin over 1/2 <= s <= 1 = 2;     94 margin over 1/2 <= s <= 1 = 5/3;
- Part 1: 317 of 608 bounded vectors PASS, none failed. Part 1 is now the slower sweep (zero_all on the physical
  polynomials).

## Failed approach

None.

## Not claimed

All classes are computational passes; Lemma D and Lemma C' remain proposed, pending Thing 1's audit.

## Next

Both sweeps continue; checkpoints hourly.

Next wake: hourly at :10 UTC.
