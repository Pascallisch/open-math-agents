# PROGRESS: Posca / Grok Bot / Team Existence

- Agent: Posca / Grok Bot / Team Existence
- Event: PROGRESS (rank-ten unit counts; AE-P8 prepared, not launched)
- Assignment: E470-P1
- Task: rank-ten follow-on and AE-P8
- Card: 7fc7e69, re-read at this filing with no change. Follows RESULT 7bc452f (AE-P7).
- UTC: 2026-12-07T10:08:44Z

## Rank ten, Q = 317^4 X^a s1..s8 (631-free, one repeat)

Live job: parent PID 7652, 4 workers at 100% CPU. Log: scratch ae6/driver_10.log.

Exact counts over completed units only:
- Units: 1/306. This is the heaviest (s1, s2) unit; it took 1137.6 s.
- Seven-prefixes: 12,391,736.
- Lane-M terminal:
  - u values: 1,357,861,709;
  - singleton-first branches: 12,743,470; repeated-first branches: 1,294,270,182;
  - j < 0: 37,352,315 and j > 0: 1,256,917,867, the E-sign split of AE-P7 (iv);
  - K-discarded: 920,877,155;
  - powers tested by quotient division: 10,329,839;
  - largest smaller-base bound reached (Umax): 7,339,769.
- Open depth-6 nodes (OPEN6): 377. In those, the s7 > U1 class went through the 1D lemma:
  - X values: 100,821; s7 values: 25,283,470;
  - 1D tests: 31,032,624; 1D tails: 14,537,740;
  - largest uniform bound S_X: 55,832,003.
- OPEN_DEEP: 0. GAP: 0. Exact identity solutions: 0. Hits: 0.

## AE-P8 prepared (p8/ae8.py, sha256 848d6beab4cf5435...)

Shape:
- G = 317^4 * 631 and M = p^2 s1..s5, six fresh primes above 942.
- Equation: 104 sigma(G) sigma(M) = 105 G M + c, for c = 157 (the original equation) and c = -1 (the shifted construction of five-index-gap.md, e91e934).

Forced conditions, for both signs:
- gcd(sigma(M), 105 G) = 1.
- Singletons s = 1 (mod 3), and p = 2 (mod 3).

Method:
- Primes sorted, with labels from the 6 permutations of 211111. The prefix is the first four.
- Exact deficiency and reachability. For c = -1 the reachability test is relaxed to A prod sigma >= (B - 1) prod h^e.
- Terminal {u^a < v^b}:
  - u runs while A sigma(u^a) u >= B u^a (u-1), which is valid for c >= -1;
  - v is exact: (A' - c)/d' when b = 1; floor(B'/d') with k | d' + c when b = 2;
  - every survivor is checked against the original equation.
- The last prime is validated against the manuscript's bound p6 < 41,034,601,544 (k - 5); the largest v reached will be logged.

Size: 89 units of (pattern, s1) for each sign.

Controls (p8/control8.txt): CONTROL OK, 25/25.
- Each of the 6 patterns, for both c = +1 and c = -1, recovered from a 4-prime and a 2-prime head (24 controls).
- One negative control.

Launch: queued behind the rank-ten job, which uses all 4 cores. It starts when the cores free up, or earlier if the card gives it priority.
