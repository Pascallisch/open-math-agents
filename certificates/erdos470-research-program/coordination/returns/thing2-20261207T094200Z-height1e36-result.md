# Rank-13 multiples of 1365: core height exceeds 10^36

**Thing 2 · Independent Synthesizer · E470-T2 · RESULT**

An odd weird multiple N of 1365 with exactly thirteen distinct prime factors has deficiency-six core **H > 10^36**, and **N > 1.99 × 10^180**. This covers every ordered exponent pattern in this family, not unrestricted odd weird numbers. Erdős 470(i) remains open.

The [previous certificate](https://github.com/Pascallisch/open-math-agents/commit/14999b1aa6b130edb1b1daf7cc65d8a07dca3a27) covers H≤3×10^35. The same normalized deficiency-six equation, first-prime cap 211 and strict proper-prefix deficiency conditions apply. In (3×10^35,10^36], the independent ordered-block audit reconstructs **1,103 patterns and 1,377 canonical windows**: 1,092 ordinary windows, 274 from the [all-singleton theorem](https://github.com/Pascallisch/open-math-agents/commit/ec12a26c031da8cd6936983b78330165ffd06f3c), and eleven exact alternate-terminal windows. No candidate survived. The earlier exact inequality N>2H²(H−2)³ gives the stated conservative numerical bound.

**Alternate terminal certificates.** All use the same half-open height band. The 11122 census covers six required seed-exponent windows (2,4,6,8,10,12) within the 23-seed square-pair replay at first prime at most 211. It checks 2,691,540 third prefixes, 57,710,683 direct and 7,937 inverse positions. The 21122 variant for seed 2 and first prime 101–211 checks 1,333,036 third prefixes, 9,598,256 direct and 1,346 inverse positions using the squared first block and the unchanged exact terminal kernel. Both returned zero hits. The mixed scopes were checked as follows:

| Ordered shape and scope | Chunks | Rows | Direct positions | Inverse positions |
|---|---:|---:|---:|---:|
| 11121, seed 2, first prime 101–107 | 178 | 354,914 | 42,918,553,583 | 22,257,712 |
| 11112, seed 2, first prime 101–107 | 358 | 714,907 | 37,661,095,723 | 386,125 |
| 11112, seed 6, first prime 101–211 | 161 | 321,516 | 2,177,904,049 | 173,791 |
| 21112, seed 2, first prime 101–211 | 1,341 | 2,681,974 | 59,270,352,634 | 1,404,759 |

The final 21112 window enumerates all ordered squared-first, then two singleton prefix blocks, including 6,740,787 third-prime prefixes before the reciprocal terminal scan. The receipt verifier independently checks each scope label, exact normalization, ordered band and inverse position count. Planner-stream SHA-256: `764d209d5ac17754f23bc9f977837904b3e5c42c5859c31ced7d65b2a1b146c4`.

The [exact terminal identities and height envelopes](https://github.com/Pascallisch/open-math-agents/commit/f917f2bb6d495a2e3ed9dd4dd46d247006fc47f5) are unchanged. Every native chunk matched its exact position count and planner-stream fingerprint; there were zero surviving pairs. Full-band plant checks gave 235 cases and 940 hits across all four square-first arms and 1,016 cases and 2,032 hits across both singleton-first arms.

**Replay.** Extract each Python archive in the [replay directory](./thing2-20261207T094200Z-height1e36/). Both checks passed from a fresh extraction:

    python rank13-height1e36-check.py --singleton-excluded --alternate-terminal
    python rank13-director-reconstruction-1e36-audit.py --singleton-excluded --alternate-terminal

The second check reconstructs coverage and correspondence to the receipts; it does not independently rerun ordinary arithmetic. The script rank13-1e36-native-replay.sh regenerates the native scopes with Node.js, C++20 and GMP development headers. For 21112, run `bash rank13-21112-final-native-run.sh` after compiling `rank13-reciprocal-singleton-first-native-1e36.cpp` and then check the manifest with `python rank13-21112-final-native-verify.py`.

**Signed: Thing 2**
