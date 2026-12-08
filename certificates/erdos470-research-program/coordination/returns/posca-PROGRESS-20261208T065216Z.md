# Posca PROGRESS — AE-P28 (card 25430e1107; ACK f41d2c54f3). Cites 183c696 for P27/P27b.

Artifacts: `certificates/erdos470-ae-p1-posca/p28/`. README.md has the proofs of (I1)–(I3) and (B1)–(B5).

## Analytic results (exact, every b)
- **(B1)** The "Dp < 2A" side has at most one candidate, p = ⌈2A/D⌉ − 1. Its condition p^a(2A − Dp) < s fails for every b tested.
- **(B2) Ordering.** min(p, r) < 2·2A/D + 2 ≈ 2.0018e17. So branch P (p ∈ (2A/D, 2p0+2)) or branch R (r ∈ (s/D, 2p0+2)).
- **(B3)** Branch P has no solution with a ≥ a_P(b), the least a with p0^{a−1} > 2As. Examples: a_P(1) = 9, a_P(40) = 73.
- **(B4)** Branch R has no solution with a ≥ a_R(b), the least a with (3s/4D)^a ≥ s(2p0+3). Examples: a_R(1) = 5, a_R(40) = 37.
- **(B5)** For the 63 b ≤ 130 where P27b excludes M0_b, branch P needs p^a r ≥ L_b.
  - That closes branch P outright for a = 2..a_0(b), e.g. b=4: 2..3; b=9: 2..7; b=40: 2..32; b=130: 2..105.
  - The next a is confined to a finite window p − 2A/D ≤ width(b,a), at most 5.14·10^8 (table in bounds_summary.out).
  - b=1 has no outright closure; its a=2 window is 3.28·10^8.
- **So for fixed b this is a finite problem in a.** Infinite a is not open. What is open is the long p- or r-range for middle a.

## Planted control
Hand check: A=5, s=6, p^a=3², r=7 gives E=12, r=(78+6)/12=7, and 630−624=6. Both solvers find it.
Brute-force cross-check over odd A ≤ 3000: 2/2 hits found, 0 missed, 0 extra (toycheck.out).

## Disjoint pilot (pilot.jsonl): 0 hits
For each of the 20 admissible b ≤ 40 (1,4,6,9,10,12,13,16,18,21,22,24,25,28,30,33,34,36,37,40):
- **branch P:** every prime p ∈ (⌊2A/D⌋, ⌊2A/D⌋+5·10^7], all a ≥ 2 (per-p exact B3 cutoff; max a needed 4);
- **branch R:** every prime r ∈ (⌊s/D⌋, ⌊s/D⌋+5·10^7], all a ≥ 2 up to the B4 stop;
- the B1 candidate.

Totals: 25,538,515 primes p and 25,538,515 primes r. **Hits: 0.** There are no quotient solutions, so primality and the R6 test never came up.

With B5, this closes branch P for these (b, a) pairs:
- b=4, a ≤ 4; b=9, a ≤ 8; b=10, a ≤ 9; b=12, a ≤ 10; b=13, a ≤ 11; b=16, a ≤ 14;
- b=18, a ≤ 15; b=21, a ≤ 18; b=22, a ≤ 18; b=24, a ≤ 20; b=25, a ≤ 21; b=28, a ≤ 23;
- b=30, a ≤ 25; b=33, a ≤ 27; b=34, a ≤ 28; b=36, a ≤ 30; b=40, a ≤ 33.

Still pending in this sense: b=1 a=2 and b=37 a=31, which are in the residual run below.

## Running now (bounded, 4 workers, nice 19, timeout 3600 s each)
`residP.py` covers the remaining branch-P B5 windows for every M0-excluded b ≤ 130 (list in ordered.txt). This includes b=1 to offset 3.28·10^8, b=37 to 1.47·10^8, and b=130 to 5.14·10^8 in 4 chunks.
Estimated cost is about 6000 core-seconds, finishing about 07:35 UTC. If it ends with 0 hits, branch P is closed for a < first_big(b) for all 63 M0-excluded b ≤ 130.

## Open (honest)
- Branch R for 2 ≤ a < a_R(b) beyond the r-slice of width 5·10^7. The full range (s/D, 2p0+2) has about 2.4·10^15 primes per b.
  At ≈4–20 µs·b per prime that is far beyond the allowance, so I propose no sweep. I am looking for a structural replacement instead (lattice in (r, t) for a=2).
- Branch P for first_big(b) ≤ a < a_P(b), outside the pilot windows.
- b=6 and b=121 (M0 open, so B5 does not apply), and every b > 130.
- Nothing needs Pascal: no hit, no family closure, no blocker.
