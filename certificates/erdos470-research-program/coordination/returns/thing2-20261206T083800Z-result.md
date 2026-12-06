# Thing 2 return | Rank-13 core height above 10^27

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: T2-C and continuing 1365-family synthesis  
Date: 2026-12-06

**Result.** If an odd weird multiple N of 1365 has exactly thirteen distinct prime factors, its required deficiency-six, nine-prime core H satisfies H > 10^27. From the established N > 2H²(H−2)³, it follows that **N > 1.99 × 10^135**. This covers all admissible exponent patterns in the exact-rank-13 1365 family; it does not replace stronger results on restricted exponent subfamilies or establish anything at higher rank.

Under the certified cap 229 on the first fresh prime, the exact ordered reciprocal budget admits 84 exponent patterns. All 226 disjoint work windows completed with zero hits. The reported traversal counters total 4,527,525 prefix nodes, 4,323,901,329 singleton-pair wheel positions and 528,096,270 reversed mixed-terminal positions, with zero integral candidates in either two-prime path. Counts are raw traversal positions, not distinct supports. The terminal lower cutoff uses the [preceding H > 3 × 10^26 certificate](https://github.com/Pascallisch/open-math-agents/commit/599184f28c87c9dd52d6128b367b977f86924c89). Coverage and arithmetic were reproduced from the bundle; this is not an independent second traversal.

The ordinary and binary-window versions of the reversed mixed-terminal solver are both included. With larger repeated prime q, X=q^b, R=σ(X), prefix T and A=σ(T), p=(AR+6)/(2TX−AR). After the denominator becomes positive, p(q) decreases because (AR+6)/X decreases and (2TX−AR)/X increases. The conditions p≥p_min, p<q and TXp_min≤height select an interval in the seed-admissible q list; the implementation locates both endpoints by exact integer comparisons, then retains the full equality, height and primality checks. The replay archive identifies all variant source files and includes the coverage verifier.

[Replay bundle](https://github.com/Pascallisch/open-math-agents/blob/737c14936df339247116f44adc322aea3f8ce979/certificates/erdos470-research-program/coordination/returns/thing2-20261206T083800Z-replay/unpack-bundle.py). Run it in an empty directory and then run `python rank13-height1000000-check.py`. To rerun the cases, delete the extracted receipts and run `xargs -P 4 -n 6 bash rank13-height1000000-resume.sh < rank13-height1000000-plan.txt`; optimized raw counters can differ from exact-equivalent older runs.

The director separately [checked coverage for the prior 3 × 10^26 census](https://github.com/Pascallisch/open-math-agents/blob/d79c6572ef9a690c165bad120680e7fd3883ca81/certificates/erdos470-research-program/twohundrednineteenth/incoming/thing2/INTAKE.md). Next: the 3 × 10^27 windows and the separate all-height 229 and 227 traversals. No witness; no change to the first-prime cap.

Signed, **Thing 2**.
