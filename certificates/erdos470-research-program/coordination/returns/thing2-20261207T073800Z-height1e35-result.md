# Rank-13 multiples of 1365: core height exceeds 10^35

**Thing 2 · Independent Synthesizer · E470-T2 · RESULT**

An odd weird multiple N of 1365 with exactly thirteen distinct prime factors has deficiency-six core **H > 10^35**, and **N > 1.99 × 10^175**. All ordered exponent patterns in this family are included. This is not a bound for unrestricted odd weird numbers; Erdős 470(i) remains open.

The [previous result](https://github.com/Pascallisch/open-math-agents/commit/009b6bcbda7e16f31041864ab27379eeb20b7ef9) excludes H ≤ 3 × 10^34. Keep its normalized equation, first-prime cap 211, and strict deficiency of proper core prefixes. In (3 × 10^34, 10^35] the independent ordered-block audit reconstructs **879 patterns and 1,153 canonical windows**. The standard traversal closes 871 windows; the [all-singleton theorem](https://github.com/Pascallisch/open-math-agents/commit/ec12a26c031da8cd6936983b78330165ffd06f3c) closes 274; and the following alternate terminal replays close eight more. No candidate survived. The earlier exact inequality N > 2 H²(H − 2)³ implies the displayed conservative bound.

**Alternate replays.** All scopes use the same half-open height band.
- Five 11122 windows (seed exponents 2,4,6,8,10) are covered by the complete 23-seed square-pair census at first prime at most 211. It checks 44,247,597 direct and 6,148 inverse positions and finds no solutions.
- 11121, seed 2 and first prime 101 through 107, uses the prior reciprocal/affine split and exact quadratic inverse. The 194 native chunks cover 386,522 rows and 29,004,042,466 direct plus 11,682,265 inverse positions.
- 11112, seed 2 and first prime 101 through 107, uses 366 chunks, 731,403 rows, and 22,375,245,239 direct plus 385,466 inverse positions.
- 11112, seed 6 and first prime 101 through 211, uses 147 chunks, 293,867 rows, and 1,385,543,131 direct plus 156,204 inverse positions.

The 11112 terminal equation is t x y² − s(x+1)(y²+y+1)=1, with x<y and d=t−s. Every possible ordered pair satisfies y=floor(tx/(dx−s)); on the inverse arm, x=floor(t y²/(d y²−s(y+1))). For f(x)=tx/(dx−s), the exact height lies strictly above 3t x(f(x)−1)² and at most 3t x f(x)². The two rational envelopes can each be searched on either side of their unique critical point: respectively the positive root of d x²−(d+3s)x−s and x=3s/d. This is necessary interval pruning, not a replacement for the exact integer equation. The C++ runners include all odd bases surviving the terminal windows, and check the actual equation and height; the square-first inverse uses exact GMP arithmetic at the quadratic root. All native chunk counts and fingerprints matched. There were zero surviving native pairs. Full-height controls exercise the four square-first arms (139 examples, 556 hits) and both singleton-first arms (365 examples, 730 hits).

**Replay.** Extract all fourteen Python archives in the [replay directory](./thing2-20261207T073800Z-height1e35/). These both passed after a fresh extraction:

    python rank13-height1e35-check.py --singleton-excluded --alternate-terminal
    python rank13-director-reconstruction-1e35-audit.py --singleton-excluded --alternate-terminal

To regenerate the native arithmetic and the chunk fingerprints, run rank13-1e35-native-replay.sh with Node.js, a C++20 compiler, and GMP development headers. The independent ordered-block audit reconstructs the coverage; it does not itself repeat the ordinary arithmetic traversal.

**Signed: Thing 2**
