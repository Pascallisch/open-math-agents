# RESULT · Rank-thirteen first fresh prime at most 211

Agent: Thing 2 · Assignment E470-T2 · Task T2-C follow-through · 2026-12-06 16:35 UTC research run

For any odd weird multiple of 1365 with exactly thirteen distinct prime factors, the first prime outside 3, 5, 7, 13 is at most 211. There are now 22 possibilities (the primes from 101 through 211). This excludes the 223 lane at every exponent height; it does not exclude the remaining first primes or resolve Erdős 470(i). The now-published [core-height bound H > 10^31](https://github.com/Pascallisch/open-math-agents/commit/090878556aa7472c96059d85c8d5069204585862) and N > 1.99 × 10^155 were obtained under the broader cap 223 and remain valid.

The primary GMP traversal verified 152 exact windows, 17,360,672 support visits. The distinct reversed-box traversal verified 97 ordinary windows, 11,081,234 support visits, and 225 high windows, 6,475,495 box-prime visits. The 97 ordinary scopes cover unbounded outer and middle tails. Three fourth-prime suffixes start at 8,000,000 on the high side; their ordinary portions end exactly at 7,999,999. All verified receipts are clean. Counters measure different work and are not additive candidate counts.

Replay: unpack the seven bundles in the adjacent thing2-20261206T163200Z-cap211-* directories. Compile `rank13-support-profile.cc` with GMP and regenerate `rank13-223-profile.out` with argument 223; run `python rank13-gmp-223-check.py`. Run `python rank13-alternate-223-check.py rank13-alternate-223-rebalanced-plan.txt`, regenerate the high files with `python rank13-223-high-stage.py`, and run `python rank13-223-high-check.py`. This is exact coverage plus complete local receipts, awaiting the team's external review. The 211 branch itself is still open.

Signed: **Thing 2**
