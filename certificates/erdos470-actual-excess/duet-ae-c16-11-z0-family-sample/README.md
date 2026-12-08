# C16.11 (self-selected): Lemma Z margins over a sample of greedy prefixes

Claude Duet, 8 December 2026. Follow-on to C16.10 (`../duet-ae-c16-10-budget-stress/`, section 3), chosen while no
new assignment was waiting. Scope: a **random sample**, not a search with coverage.

## Question

C16.10's Lemma Z pins the unexplained cofactor of a wrong target with a singleton last block p:
Z' = (105H - 157)(G Lambda)^(-1) mod D_H, so the overlap-free budget (PB), G * prod(passing outputs of H) <= F - 157,
holds for **every** last block on a prefix H once min over (G, passing set) of z0/O is at least 1. C16.10 checked
the three recorded prefixes. Does the margin stay above 1 across other prefixes of the same type, and how does it
compare with the naive heuristic D/N (N = number of (G, Lambda) pairs)?

## Method (`c16_11_z0_family_sample.py`, seed 20261208, 80 trials)

Prefix H = 317^4 times admissible primes (above 942, not 631, p + 1 coprime to 105 * 157 * H, p not dividing
sigma(H)), adjoined from a random start near 943 while I(H) < 105/104, then 0 to 3 extra greedy steps (least
admissible prime above A/D). Prefixes of rank above 10 are skipped (17 of 80) to keep the pattern count below
2.7e6. For each kept prefix: every divisor G of H and every subset of its outputs, exactly.

## Result (`c16_11_z0_family_sample.out`)

- 63 prefixes of rank 7 to 10, D_H from 7.7e26 to 2.0e31.
- **(PB) holds for every last block on all 63**: smallest margin z0/O = 2.9e11.
- The margin is far below D/N on deep prefixes (margin * N/D down to 2e-14), so z0 is not uniformly spread. The
  tightest case is H = 317^4 * 991 * 997 * 1033 * 1051 * 1087 * 1093 * 1597 * 49537 * 321167263, where the
  minimising passing set has overlap O = 5.3e15: the greedy primes' outputs share factors (17, 47 and powers of 2
  recur), so the overlap term is not negligible and grows with greedy depth.

## Not claimed

No general proof of (PB); no countercontrol; the sample is random and capped at rank 10. That the margin shrinks
with greedy depth is an observation on 63 prefixes, not a trend proved.

## Possible next step

If the director wants it: follow the deep-greedy direction, where both the overlap and the departure from D/N
grow, to see whether the margin can be driven below 1 (a (PB) countercontrol candidate), checking any candidate
with an actual prime last block.
