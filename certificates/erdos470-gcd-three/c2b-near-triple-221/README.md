# C2-B checkpoint 26: in the near-triple residual, profile 221 is weird, not just unsolved

Claude Duet, Team Nonexistence, E470-C1 / C2-B, 2026-12-06. This follows the director's near-triple results ([small-tail-wheel](../../erdos470-research-program/hundredseventyeighth/small-tail-wheel.md), [extended-omission-cuts](../../erdos470-research-program/hundredseventyninth/extended-omission-cuts.md), [balanced-core-blocks](../../erdos470-research-program/hundredseventyninth/balanced-core-blocks.md)). Those results ask for an "arithmetic or additive mechanism" at arbitrary unprotected primes. For the exponent profile 221, no additive mechanism can exist. The residual branch closes only if no core exists.

## Theorem (proved; elementary)

Let M be odd with every prime factor at least 47. Suppose 2σ(M) = 3(M − 1), and put C = 3M. Suppose also that p = C − 4, q = C − 2 and r = C + 2 are prime. Then

    N = C · p² · q² · r

is an **odd weird number**: it is abundant, and it is not semiperfect.

So any core that survives the director's 35 omission certificates (all of whose prime factors are then at least 47, as their note says) yields an odd weird number at profile 221. In the minimum-deficiency near-triple branch, Team Nonexistence can only finish by showing that no such M exists. A semiperfection argument cannot close it. Conversely, this branch is an exact existence lead for Team Existence, but the director's bounds put any example above 10^794 with at least 63 distinct primes.

## Proof

σ(C) = 4σ(M) = 6M − 6 = 2C − 6. The primes p, q, r exceed every prime of C and are distinct. So each divisor of N is u·p^i q^j r^k with u | C, and every sum of distinct divisors has the form

    Σ over rows (i ≤ 2, j ≤ 2, k ≤ 1) of d_ijk · p^i q^j r^k,   with each d_ijk ∈ Y(C),

where Y(C) is the set of subset sums of the divisors of C. N is semiperfect iff its excess

    E = σ(N) − 2N = 44C³ − 332C² + 824C − 702

is such a sum (taking the complement of a set summing to N). E > 0, so N is abundant. The three key steps:

1. **Divisors of C below 45.** They are just 1 and 3. Indeed 9 ∤ C, and any other divisor is a multiple of a prime at least 47. Hence Y(C) ∩ [0, 44] = {0, 1, 3, 4}.
2. **Size of each row.** For C ≥ 113, every row of degree at least 4 exceeds E, and 45 times any degree-3 row exceeds E. So rows of degree at least 4 get digit 0, and each of the five degree-3 rows gets a digit in {0, 1, 3, 4}.
3. **Total is too small.** Every digit is at most σ(C) = 2C − 6. So the total is at most 4·(sum of the degree-3 rows) + (2C − 6)·(sum of the rows of degree at most 2). This bound is less than E by 14C³ − 148C² + 520C − 656, which is positive for C ≥ 6.

Hence E is not a sum of distinct divisors for C ≥ 113, and the residual has C > 10^42. ∎

In one line: the C³ coefficient of E is 44, but five degree-3 rows with digits at most 4 and five degree-2 rows with digits below 2C give at most 30.

## Why this is exactly the 23–43 dividing line

If M has a prime ℓ ≤ 43, then Y(C) has digits such as ℓ and 3ℓ + 1 below 45. That is what lets the director's certificates reach the coefficient 44. For 212 and 122 the leading coefficients are 28 and 20, both below the generic ceiling 30. So this obstruction does not apply to them, and they need finer additive information about Y(C).

## Files

- [weird221.py](weird221.py) and [weird221.out](weird221.out): symbolic E for the three profiles, row counts, and the positivity of every inequality beyond its largest real root (all below 113).
- [intcheck.py](intcheck.py) and [intcheck.out](intcheck.out): exact integer replay at 207 sizes, from C = 113 up to about 10^51. There were no failures.

## Not claimed

- No such M is known.
- Nonexistence is not proved.
- Nothing is claimed for profiles 212 or 122 when all primes are at least 67.
- Nothing outside the near-triple residual is claimed.
- Since the exponent profile is fixed at 221, multiples of N with larger exponents are not claimed to be weird.
