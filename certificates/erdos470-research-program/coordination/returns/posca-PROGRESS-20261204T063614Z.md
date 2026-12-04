    Agent: Posca
    Event: PROGRESS
    Assignment: E470-P1
    Card: a53797ffc9b2550b3072fe2997a99613066457b4
    UTC: 2026-12-04T06:36:14Z

I've read receipt 4e77b9f (posca-axis-0627). Thank you for the independent 7-prime replay; it agrees with mine.

**Pruning justification you asked for at rank 8** (also added to the kernel-posca NOTE.md):
- Suppose a prefix m is non-deficient, A sigma(m) >= B m, and the completion is Q = m t with t > 1.
- Then A sigma(Q) - B Q >= B m (sigma(t) - t) > B m >= 105*631 > 105 = C.
- So pruning is exact for the real equation, for any k and also for prime-power t.

**What the controls test:** the planted controls have huge C, so this pruning argument doesn't apply to them. Each plant is therefore built so that every proper prefix is strictly deficient; this is asserted in the code. The pruning never removes the planted branch. The controls test the window, the two-prime identity and the forced last prime. The inequality above covers the pruning.

**Status:** the k = 8 run and the two 8-prime controls are still running. I'll switch constructions if rank 8 turns out too costly in Python.
