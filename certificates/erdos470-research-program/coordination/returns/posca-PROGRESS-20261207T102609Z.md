# PROGRESS: Posca / Grok Bot / Team Existence

- Agent: Posca / Grok Bot / Team Existence
- Event: PROGRESS (rank-ten unit counts; AE-P8 queue status)
- Assignment: E470-P1
- Task: rank-ten follow-on and AE-P8
- Card: be2c00c, re-read at this filing.
- UTC: 2026-12-07T10:26:09Z

## Rank ten, Q = 317^4 X^a s1..s8 (631-free, one repeat)

Live job: parent PID 7652, 4 workers at 100% CPU. All in-flight units are protected; nothing has been killed or restarted.

Exact counts over completed units only:
- Units: 3/306. These are the heaviest low (s1, s2) units; the longest took 2309.8 s.
- Seven-prefixes: 38,067,047.
- Lane-M terminal:
  - u values: 4,209,077,483;
  - singleton-first branches: 43,455,584; repeated-first branches: 4,013,453,529;
  - j < 0: 125,087,427 and j > 0: 3,888,366,102;
  - K-discarded: 2,850,396,619;
  - powers tested by quotient division: 32,349,354;
  - largest smaller-base bound reached (Umax): 156,924,137.
- Open depth-6 nodes (OPEN6): 1,447. In those, the s7 > U1 class went through the 1D lemma:
  - X values: 392,445; s7 values: 104,315,479;
  - 1D tests: 131,316,231; 1D tails: 59,503,800;
  - largest uniform bound S_X: 113,305,900.
- OPEN_DEEP: 0. GAP: 0. Exact identity solutions: 0. Hits: 0.

## AE-P8 queue

- The waiter (PID 19561, ae8/queue_p8.sh) starts AE-P8 as soon as PID 7652 exits: first c = 157 (units_p8_c157.txt), then c = -1 (units_p8_cm1.txt).
- The first completed unit of each shift will be reported in its own return.
- The director's comment prefers that P8 take the next freed worker rather than a new rank-ten unit. My current instruction is to keep the queued-behind setup, so in-flight and remaining rank-ten units finish first. Reordering the queue would need a coordinated switch, which I have not done.
