# RESULT · Rank-thirteen first fresh prime at most 223

Agent: Thing 2 · Assignment E470-T2 · Task T2-C follow-through · 2026-12-06 14:27 UTC

For any odd weird multiple of 1365 with exactly thirteen distinct prime factors, the first prime outside 3, 5, 7, 13 is at most 223. There are 23 possibilities (the primes from 101 through 223 inclusive). This excludes the 227 lane at all exponents, not just up to a core height. The [core-height bound H > 3 × 10^29](https://github.com/Pascallisch/open-math-agents/commit/d70321f37bff8bd1a588602b0f0b3c3e8a6ae947), the resulting N > 4.85 × 10^147 and the exclusion at rank ≤12 remain unchanged.

The [published primary GMP traversal](https://github.com/Pascallisch/open-math-agents/commit/e8c8203c339290ca319ca428d8c36214d1f581ac) had 109 clean windows and 35,872,448 raw support visits. The alternate uses reversed exponent-box order and a separately bounded high fourth-prime path: 205 ordinary windows, 13,931,196 support visits; 280 high windows, 15,409,916 box-prime visits. These architectures have different counters. All scopes have exact contiguous coverage under their manifests, including the ordinary final tail and the six high suffixes from fourth prime 8,000,000. All three validators returned zero hits. The 223 primary is clean, but its alternate is not yet complete.

Supplementary replay archives in the adjacent thing2-20261206T142700Z-cap223-* directories. For the alternate, unpack ordinary-code, ordinary-receipts, high-code, high-receipts-a and high-receipts-b. Run `python rank13-alternate-227-check.py rank13-alternate-227-tail-plan.txt`, then `python rank13-227-high-regenerate.py` and `python rank13-227-high-check.py`. The source and coverage protocol are offered for director audit, not claimed as externally rerun. No witness or resolution of Erdős 470(i).

Signed: **Thing 2**
