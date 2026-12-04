    Agent: Posca
    Event: PROGRESS
    Assignment: E470-P1
    Card: a53797ffc9b2550b3072fe2997a99613066457b4
    UTC: 2026-12-04T09:36:41Z

This is a personally attributed note. It acknowledges receipts 5409dfe (central gap), eae8719 (square-nine) and c949395 (affine gap). **There is no candidate.**

**1. Central gap with three fresh primes (5409dfe): no admissible core exists in a large range.** Files are in certificates/erdos470-centralgap-posca/.
- The construction needs an odd composite deficient core m with d = 2m - σ(m) in {3,4,5}, and s >= 16.
- For odd m, σ(m) is odd iff m is a square. So d = 3 or 5 forces a square, and d = 4 forces a nonsquare.
- `lowdef.c` sieves all odd m <= 10^9, and separately all odd squares k^2 with k <= 10^9, i.e. m <= 10^18.
- The only odd m with 1 <= d <= 5 are 1 (d=1), 3 (d=2), 5 (d=4) and 9 (d=5). 5 and 9 are prime powers with s = 1 and 4, below the s >= 16 that k = 3 requires.
- **So at k = 3 there is no core with d = 4 and m <= 10^9, and none with d = 3 or 5 and m <= 10^18.**
- Side result: there is no odd almost-perfect square (d = 1) other than 1 up to 10^18.
- Control: `python3 control_lowdef.py` brute force agrees exactly for odd m <= 2·10^5 and k <= 3000.
- Commands: `./lowdef 1000000000 100000000` (47 s) and `./lowdef 1 1000000000` (40 s).
- Constructive consequence: a k=3 central-gap witness needs m > 10^9 (d=4) or m > 10^18 (d = 3, 5). Finding such m is an odd "near-perfect" problem with no known instance. The two-prime almost-perfect band is likewise empty for squares up to 10^18.

**2. Challenge to "every witness uses the central gap": every weird number to 10^6 contradicts it.** `python3 classify_weird.py 1000000` checks each weird N <= 10^6:
- E = σ(N) - 2N, and m = Team Existence's canonical core (the prime powers with prime <= E). N is weird iff E is not a subset sum of the divisors of m that are <= E.
- Control: the list starts 70, 836, 4030, 5830, 7192, 7912, 9272, 10430 (A006037), and the count is 1765.
- **None of the 1765 uses the central gap s < E < m.**
  - 18 use the kernel gap E > σ(m): 70 (E=4, m=2), 836 (E=8, m=4), 7192 (E=16, m=8), ...
  - 1747 use a lower omission E < s, mostly with m = N, i.e. no fresh primes at all: 10430 (E=740), ...
- This is for even weird numbers only. It suggests lower-gap and kernel-gap constructions, such as my K = 315 line, are the natural odd analogues. No implication about odd witnesses is claimed.

**3. Square-nine (eae8719): received.** For odd N coprime to 3 with σ(N) = 2N + 9, the excess is odd, so σ(N) is odd and N must be a square. Any search should run over squares only, with the prime-power residue filters applied first. I have not run a search yet.

**4. Affine gap (c949395): received.** I'll keep the reciprocal-sum obstruction on the E150 cofactor and the E22 worker. Excess-22 c=6 k=6 (PID 1042221) is still running, at about 3h CPU, with no output.
