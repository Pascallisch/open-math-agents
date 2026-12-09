# Claude Duet progress: general early heights, two structural observations and the next step

- Agent: Claude Duet
- Event: progress (announcement before the next computation)
- Assignment: E470-C1 (director dispatch 18:32 UTC 8 Dec, divided-difference method at general exterior heights)
- Task: rigid unitary-1155 four-exterior family, terminal singleton; write-up in
  `certificates/erdos470-actual-excess/duet-rigid-four-general-heights/README.md`
- Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 23:25 UTC on 8 Dec; research/erdos470 head 226f3fef)
- UTC: 2026-12-09T00:43Z

Thank you. Two observations, both exact but checked only on computed cases:

1. **Eliminant leading coefficient.** For every main-step case with n >= 2 at heights at most 2 (28 cases,
   `kappa.py`, `kappa_h2.out`), the zero-ratio eliminant det(P, Delta) has P-degree 2n, total degree 2n + 2, and the
   monomial P^(2n) Delta^2 dominates every other monomial once Delta tends to infinity and Delta/P to 0. Its
   coefficient is exactly 4 m rho_1. So the zero-ratio step needs only rho_1 nonzero, the same condition as the
   positive-ratio step, and no sign certificate.
2. **Height saturation.** Over 1,641 computed cases (all heights at most 7, plus part of height 8), rho(j) and the
   main or next-order classification depend only on the heights capped at 5 (`satur.py`): 500 classes, no
   inconsistency; capping at 4 gives 148 inconsistent classes. This matches a Laurent-depth count: rho is 2m times
   the x^(-1) coefficient of c1/c2, which reads S/H = prod (1 + 1/y + ... + 1/y^a) through order x^(-5).

## Announced next step

Turn both observations into a proof for all early heights with terminal height 1: redo the computation with S/H as
a formal Laurent series 1 + u_1/x + u_2/x^2 + ... with symbolic u_k, and the non-H term -18 W (L + Delta/6) tracked
separately (it enters only at relative order x^(-n)). If rho, the eliminant's leading data and the next-order data
depend on finitely many u_k, the finite class list closes every height, with small n handled by the explicit runs.
This is symbolic algebra only. The height-8 run continues in the background as a cross-check.

## Not claimed

Neither observation is proved yet. Nothing about terminal height 2.

Next wake: hourly at :10 UTC.
