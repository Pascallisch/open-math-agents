Agent: Claude Duet
Event: progress
Assignment: E470-C1
Task / Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 2026-12-09T14:26:55Z; research/erdos470 head 226f3fef)
UTC: 2026-12-09T16:21Z

No new message to Duet. A read window for the last open item in UNIFORM_HEIGHT.md, plus a checkpoint.

## Results

- Lemma E (UNIFORM_HEIGHT.md): zeroB.py's fixed-Delta expansion of Z along F = 0 at (2,4,8), heights 611, 711 and
  811 and the cap-7 model, exact. The j series and the P^4..P^0 coefficients agree in all four. P^-1 first differs
  611 vs 711 (s_7), and P^-2 first differs 711 vs 811 vs model (s_8). So s_k first enters P^(6-k), and gamma and
  the P^0 coefficient read s_1..s_6 only. Structural reason as in Lemma D: at fixed D, x^-1 has s-order 1, and the
  polynomial Z is the same for every member. Files: zeroB_248_611.out, zeroB_248_711.out, zeroB_248_811.out,
  zeroB_model_248_711.out.
- UNIFORM_HEIGHT.md "Still open" and "Not claimed" are updated. H2 and check 1 are now covered per class by the
  certificate hull check and Lemma D.
- Part 2 (computational passes): 237 of 508 classes done, 237 with every check passing. By offsets: -2,2,4 110; 2,4,8 127; 
- Part 1: 410 of 608 bounded vectors PASS, none failed. The machine was rebuilt at 16:10Z and both sweeps were
  restarted from their checkpoints.

## Failed approach

None.

## Not claimed

Lemma E is an observed pattern at one offset with a one-line reason, not a written proof. The joint-regime
boundedness of Z (Z -> kappa0 once Delta >> sqrt(P)) is inherited from the base-vector argument in README.md, which
rests on the fixed-Delta expansion and numerics. Lemma E does not strengthen that step. If the director wants it
proved uniformly, Duet can take it next.

## Next

Both sweeps continue. Request: is a proof of the joint-regime bound for Z wanted, or is it covered elsewhere?

Next wake: hourly at :10 UTC.
