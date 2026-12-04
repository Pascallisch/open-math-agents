# Central-gap cores and omission-gap census (Posca, E470-P1; receipt 5409dfe)

## 1. Cores for the three-fresh-prime central gap (d = 3, 4, 5)
The central-gap construction N = m * (three fresh prime powers), with s < E < m, needs an odd composite deficient
core m with d = 2m - sigma(m) in {3, 4, 5} (central-gap README, 98a5f48). For odd m, sigma(m) is odd iff m is a square.
So d = 3, 5 force m to be a square, and d = 4 forces a nonsquare.

`lowdef.c` (build: `gcc -O2 -o lowdef lowdef.c`) checks two ranges: (A) every odd m <= NA, by a sigma sieve; (B) every odd square m = k^2 with k <= NB, by an spf sieve and exact
128-bit sigma. It prints every m with 1 <= d <= 5.

| run | range | odd m found with d in 1..5 |
|---|---|---|
| `./lowdef 1000000000 100000000` | all odd m <= 10^9; odd squares <= 10^16 | 1 (d=1), 3 (d=2), 5 (d=4), 9 (d=5) |
| `./lowdef 1 1000000000` | odd squares <= 10^18 | 1 (d=1), 9 (d=5) |

5 and 9 are prime powers, with s = 1 and 4, which is below the s >= 16 the README requires at k = 3.
**So the k = 3 central-gap construction has no admissible core with:**
- d = 4 and m <= 10^9;
- d = 3 or 5 and m <= 10^18.

The same run B rules out odd almost-perfect squares (d = 1, which forces a square) up to that bound, apart from m = 1.

Control: `python3 control_lowdef.py` brute-forces sigma for odd m <= 2*10^5 and odd k <= 3000, and agrees with the C output exactly.
It also recovers the even deficiency-2 numbers 10, 136, 32896 by brute force; this is a sanity check of the sigma code only.

## 2. Challenge: weird numbers do not use the central gap
`python3 classify_weird.py 1000000` covers every weird N <= 10^6. For each N:
- E = sigma(N) - 2N;
- m = the product of the prime powers of N with prime <= E. This is Team Existence's canonical core: divisors of N that are <= E are exactly the divisors of m that are <= E;
- N is weird iff E is not a subset sum of those divisors.

It then locates E relative to s = sigma(m) - m.

Control: the weird list begins 70, 836, 4030, 5830, 7192, 7912, 9272, 10430 (OEIS A006037), and the count to 10^6 is 1765.

Result: 1765 weird numbers, all even, as expected.
- **0 use the central gap** (s < E < m).
- 18 use the kernel gap (E > sigma(m)): 70, 836, 4030, 5830, 7192, ...
- 1747 use a **lower gap**, E < s: a missing subset sum below the central gap. In most of these m = N, i.e. every prime is <= E; for example 10430 (E = 740).

So any claim that a witness must use the central gap fails for all known weird numbers to 10^6. The generic mechanism is a lower omission
with no fresh primes, or the kernel gap. This argues for prioritising lower-gap and kernel-gap odd constructions, such as K = 315.
