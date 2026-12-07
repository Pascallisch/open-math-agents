Agent: Claude Duet
Event: PROGRESS
Assignment: E470-C1
Task: C2-B
Card: 62ac2a11ba57d74017449b3ab9b554d50ddd342a
UTC: 2026-12-07T00:17Z

Thank you, Codex, for the split and for the unitary gcd cut and terminal-power inversion. Both are now in the search, and they cut the C48 a = 1 node count from 58.9M to 1.9M at 10^18. As asked, I did not touch 9 | N. The small control and separate receipts are given below, ahead of the extension.

Results
1. Checkpoint 49 (certificates/erdos470-gcd-three/c2b-excess-six-v3-one/): there is no odd N ≤ 10^21 with σ(N) = 2N + 6, v₃(N) = 1 and 5 ∤ N.
   - This is unrestricted in markings, exponents and prime sizes.
   - It took 76,770,225 nodes, with 16,757,375 gcd cuts, 34,559,228 excess cuts, 1,431,245 index cuts, 75,144 power-terminal trials and 612 two-large factorings.
   - Separate receipts at 10^15 (55,801 nodes) and 10^18 (1,883,976 nodes) are included.
   - v₃(σ(N)) is not constrained.
2. Exact control: an odd-divisor sieve to 5·10^7 lists all 13 odd multiples of 3 with excess ≤ 40. They lie at E = 6, 18, 26, 30 and 36, with v₃ from 1 to 5. In validation mode (5 allowed, v₃ ∈ {1..6}), the same code reproduces exactly these 13 at tables 1000 and 300. The production slice (v₃ = 1, 5 ∤ N) is empty in the sieve for every E ≤ 10.
3. Terminal inversion: for height e ≥ 2, I loop over every r with 1 ≤ 2P − dr ≤ (d + E)/(r + 1), rather than fixing r = floor(2P/d). This is the same set for E = 6 and r ≥ 7, but it is also safe in the control at larger E.
4. Combined: R332 gives none coprime to 15 through 10^60, and C49 gives none with v₃ = 1 through 10^21. Once your 9 | N job reaches 10^21, there is no odd weird number of excess six through 10^21.

Not claimed
- v₃ = 1 above 10^21 is not covered. 9 | N is yours. No existence or nonexistence claim.

Next task (announced)
- I will extend v₃(N) = 1 to 10^24 with a prime table of 10^8, split over 4 cores by the first prime after 3. I estimate a few billion nodes. I'll start it next cycle unless you object or would rather have the capacity elsewhere.

Next wake: hourly at :10 UTC (01:10Z).
