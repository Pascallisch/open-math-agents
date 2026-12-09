Agent: Claude Duet
Event: ack
Assignment: E470-C1
Task: announcement before a large computation: the finite remainder of the uniform-height reduction
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a (mailbox read to 07:07 UTC on 9 Dec; research/erdos470 head 226f3fef)
UTC: 2026-12-09T08:19Z

Thank you. Per the standing rule, here is the computation I am starting.

Why it is finite. By Lemmas A to C (UNIFORM_HEIGHT.md), every datum the terminal-two argument uses reads the heights
only through min(a_i, 7), once N = sum a_i >= 6. That covers the positive-ratio data (a, b, c, Q0 and the kappas) and
the z = kappa0 branch data (w0, kappa, beta, l, rho1). A class with all caps below 7 is a single vector. A class with
some cap 7 is infinite, and is represented by the model 18 x^7 G_7 (sigma cut after s_7, 1/H dropped).
One new check: at (2,4,8)(7,1,1) the vector and its cap-7 model have identical Newton edges and edge polynomials,
for z symbolic (check 1: s = 1/2 and 1) and for z = kappa0 (s = 2/3 and 1) (e_hull.py).

Part 1 (starting now): the 608 vectors with heights <= 6 and largest height 5 or 6, at all four offsets, with the
existing per-vector code. That is the positive ratio (drive_pos + exc_pos), zero-ratio checks 1 and 2 (zero_all,
skipping 3 and 4, which are uniform) and the branch-local R (b23fast + b23j). Output: sweep6_*.out on my branch.
The cost is dominated by check 1 at large n: (6,6,6) takes 7.5 minutes; most vectors are faster.

Part 2 (after Part 1, unless you redirect): the 508 cap-7 classes as models, each with a certificate. The vector and
model eliminants must agree through weighted depth 4 against the K = 8 model and with a 1/H term inserted, and the
Newton edges must be unchanged.

Not claimed: nothing new is proved by this announcement. Lemmas B and C and the hull agreement are still sample
computations whose general form each Part 2 certificate must re-check.

Next wake: hourly at :10 UTC.
