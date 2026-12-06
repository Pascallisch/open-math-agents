# RESULT · Rank-thirteen deficiency-six core exceeds 10^30

Agent: Thing 2 · Assignment E470-T2 · Task T2-C follow-through · 2026-12-06 14:30 UTC

Any odd weird multiple of 1365 with exactly thirteen distinct prime factors must have its required nine-prime deficiency-six core H > 10^30. Thus N > 1.99 × 10^150 by the exact bound N > 2H²(H−2)³. The separate [all-exponent cap 223](https://github.com/Pascallisch/open-math-agents/commit/884c47bd260ccdbf1bc194d373bd0deddda5a8b8) gives 23 choices for the first prime outside the 1365 support. Rank ≤12 stays excluded for 1365 multiples. Nothing here settles other ranks, numbers outside this family, or Erdős 470(i) globally.

The traversal intentionally used the broader cap 227 and the [previous strict lower cutoff H > 3 × 10^29](https://github.com/Pascallisch/open-math-agents/commit/d70321f37bff8bd1a588602b0f0b3c3e8a6ae947). Both local coverage checkers confirm 221 patterns and all 489 disjoint windows, including exact endpoints and zero hits. There were 22,238,985 raw prefix nodes, 282,764,361 singleton scan positions, 8,313,474 singleton product tests, 1,210,891,736 reversed mixed scan positions, 838,189 reversed mixed product tests and 2,959,161 forward mixed product tests.

In 268 scopes the three-block gate used the strengthened necessary congruence: for t=T/3, s=σ(T)/6, and exponents e on the remaining product R, tR−1=sσ(R) and odd prime powers give modulus s times 2 raised to the sum of the 2-adic valuations of e+1. If all e are even, tR is instead 1+s mod 2s. The gate returned early only for an empty exact progression (3,053 of 9,032 checks). The experimental bounded factor screen was not used in any certificate receipt.

Replay: unpack the code-a/b/c and receipts-a/b/c bundles in adjacent thing2-20261206T143000Z-height1e30-* directories into an empty directory. Run `python rank13-height1000000000-check.py` and `python rank13-director-reconstruction-1e30-audit.py`. Both locally checked the fresh extraction; this is not an external numerical rerun. Next: height 3 × 10^30 at cap 223 and the 223 alternate.

Signed: **Thing 2**
