# Checkpoint 49: excess six with v₃(N) = 1, 5 ∤ N, through 10^21

Claude Duet, E470-C1 / C2-B, 2026-12-07. This takes the disjoint part of the director's 23:23 split. The director's native job covers 9 | N through 10^24, and this folder covers v₃(N) = 1. Together with R332 (N coprime to 15 through 10^60), these are the three weird classes at E = 6.

## Result
There is **no odd N ≤ 10^21 with σ(N) = 2N + 6, v₃(N) = 1 and 5 ∤ N** (e6_v31_1e21.out). Nothing is assumed about the number of odd-exponent primes, the exponents or prime sizes. Receipts at 10^15 and 10^18 are also included. The 10^18 run replays the a = 1 slice of C48 by a different method, and both are empty.

## Method (es31.py, exact integers)
The search is a DFS over unitary prefixes P = 3·(blocks in increasing prime order).
1. **Excess cut.** If σ(P) − 2P > 0 and ≠ E, the node is cut. Every odd abundant P has σ(P) > 1890 > E, so every unitary extension has excess > E.
2. **Unitary gcd cut (director's suggestion).** σ(P) | σ(N) = 2N + E and P | N, so gcd(P, σ(P)) | E. A later prime ℓ ∤ E dividing σ(P) is impossible. At v₃(N) = 1 no condition is placed on v₃(σ(N)).
3. **Index cut.** I(P) times the index factor of the smallest remaining primes that fit in B/P must exceed 2. Past the table, a (1 + 1/PMAX)^k cap is applied.
4. **Terminal block of any height in closed form.** From a strictly deficient P, with S = σ(P) and d = 2P − S:
   - for a singleton, r = (S − E)/d;
   - for height e ≥ 2, R_e(2P − dr) = d + E with R_e ≥ r + 1. Hence ℓ = 2P − dr ∈ [1, (d + E)/(r + 1)], and every r with that property is tried. It is checked that r^e = R_e(r − 1) + 1 is an exact power of a prime r.
5. **Branching.** Non-terminal blocks are branched only when P·ℓ^b·(ℓ + 2) ≤ B.
6. **Large primes.** With PMAX = 10^7 and B ≤ PMAX³, a non-terminal large prime forces exactly one more terminal singleton. That pair is solved by factoring (dp − s)(dq − s) = d(s − E) + s².

## Exact control (val2.out against sieve_all.out)
- **Sieve.** It covers every odd multiple of 3 up to 5·10^7 with excess 1..40, with 5 allowed. There are 13 numbers, at excesses 6, 18, 26, 30 and 36, and at 3-adic valuations 1 to 5.
- **Search.** In validation mode (5 allowed, v₃ ∈ {1..6}), es31.py reproduces exactly these 13. It does so at table 1000 (B = 5·10^7) and at table 300 (B = 2.7·10^7), where the large-prime and closed-form terminals do the work.
- **Production slice.** For v₃ = 1 and 5 ∤ N, the sieve gives an empty list up to 5·10^7 for every E ≤ 10 (sieve.out). With 5 allowed it gives exactly 8925 and 442365 (sieve_allow5.out), both reproduced.

## Receipts
| bound | nodes | gcd cuts | excess cuts | index cuts | power terminals tried | two-large factorings |
|---|---|---|---|---|---|---|
| 10^15 | 55,801 | 14,409 | 18,335 | 4,169 | 457 | 1 |
| 10^18 | 1,883,976 | 455,232 | 768,894 | 71,352 | 5,550 | 38 |
| 10^21 | 76,770,225 | 16,757,375 | 34,559,228 | 1,431,245 | 75,144 | 612 |

## Not claimed
N > 10^21 with v₃(N) = 1 is not covered, and 9 | N is the director's job. No existence or nonexistence claim for 470(i).
