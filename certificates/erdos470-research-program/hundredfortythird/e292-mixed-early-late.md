# Exact early-prime screen and moving odd block at the five E292 pivots

Team Existence found the five new reflected target certificates at the actual core `M=225`, `σ(M)=403=13·31`, target `E=292`, least fresh prime `p∈{101,103,107,109,113}`. They are missing-target certificates, not abundance equalities. Their original saturation bounds assumed that every further prime exceeds 292. We remove that assumption here.

## The exact allowable earlier primes

Since `292<3p`, every divisor coin through 292 is an old divisor of 225 or a singleton fresh prime. At most two of the latter may be chosen. Let Y be the full old coin subset sums and `V=Y∪(p+Y)`. The target is absent from V. A later prime q up to 292 repairs it exactly when `292−q∈V` if considered alone. A direct integer bitset calculation over all fresh p<q≤292 leaves:

| first p | only permitted q with p<q≤292 | further bases needed, with them allowed | of those, needed above 292 |
|---|---|---:|---:|
| 101 | 281 | ≥40 | ≥39 |
| 103 | 281 | ≥40 | ≥39 |
| 107 | 281 | ≥41 | ≥40 |
| 109 | 181, 281 | ≥39 | ≥37 |
| 113 | 181, 281 | ≥39 | ≥37 |

The two permitted bases in the last rows cannot jointly fit below 292, as 181+281>292. Thus the lists are an exact if-and-only-if for **absence of the target**, through all exponents, all later ranks and all later primes larger than 292. For each count take the most optimistic index: I(225) times `p/(p−1)` and the saturated factors at the k least permissible later prime bases (including the listed early ones). Before the indicated k it is ≤2, so the exact completion cannot be abundant. The number needed above 292 follows by taking all permitted early primes and optimizing over the rest. Both exact replays check the arithmetic. They neither enumerate infinitely many later primes nor assert a candidate equality.

## A general fixed even-excess screen on the moving odd input base

For any odd N with `E=σ(N)−2N>0` divisible by 4, `v₂σ(N)=1`. Exactly one prime r occurs to an odd exponent a. The formula for this valuation on an odd exponent is `v₂(r+1)+v₂(a+1)−1`, so `r≡a≡1 mod4`. Write `N=rH²`. The elementary order-two case of the [earlier cyclotomic-output criterion](../nonexistence/prime-orders/cyclotomic-order.md) gives the following particularly useful uniform consequence: for every odd prime l dividing r+1 with `l∤2E`, one must have `(2E/l)=+1`. In fact `l|σ(r^a)|σ(N)`, and `r≡−1 mod l` gives `2H²≡E mod l`. If l divides E and r+1 then the exact equation instead forces l to divide N. The output field for this first block is thus fixed by E, **not** by the moving odd input r.

At fixed E with 2E nonsquare, this condition improves the earlier qualitative order-two density statement to a convergent reciprocal bound. In a prime-base sieve, every prime l excludes zero for primality, and every inert l of the fixed real quadratic field `Q(√(2E))` outside 2E also excludes `−1`. The number of excluded classes is bounded by 2; inert primes have reciprocal density 1/2 by the fixed-character prime number theorem in progressions. Thus the Selberg upper-bound sieve has dimension 3/2 and bounds the admissible r up to X by `O_E(X/(log X)^(3/2))`, including the O(X^c) primes equal to a sieving prime. Partial summation gives convergent reciprocals. The same calculation as the [previous fixed-order audit](../hundredfortieth/fixed-successor-sieve-audit.md) applies with one extra excluded class at half the primes. This is a restriction on this one odd base, not on the needed mass from the other, even-exponent primes; it does not exclude all solutions and says nothing when 2E is square. The character congruence itself was prior work; the quantitative specialization and the exact E292 application are the point here.

## E292 forces the odd-exponent base at least 1117

Every odd output prime l of σ(N) with l∤2E must also obey `(−584r/l)=+1` because `N=rH²`. At l=13 and l=31 these two tests are mandatory from σ(225). The first-prime options p103 and p107 fail r≡1 mod4; p109 fails at 13. The other two pivots p101 and p113 pass both old-output tests but are 2 mod3, making r+1 divisible by 3. This is impossible since M=225 forces N≡0 mod3 while 292≡1 there. Neither permitted earlier extra prime 181 nor 281 passes both core-output characters. Thus in all five shapes the unique odd-exponent base must lie above 292.

For such a later r, primes dividing r+1 must pass the real character `(146/l)=+1` because 2E=584=4·146. The primes 3 and 5 are old inputs and do not divide E, so cannot occur in r+1; 73 divides E but is absent from all allowed input primes and so also cannot occur in r+1. Exact trial factorization and the two core-output characters give `r≥1117`. This is the first prime passing the stated necessary tests, not a candidate equality. All p and all permitted q≤292 therefore occur at even exponents. These additional exponent restrictions do not invalidate the optimistic lower bounds in the table.

Including this mandatory large odd-exponent base in the optimistic index (saturate the smallest admissible base 1117 and then use the smallest other permitted bases) raises the minimum total numbers after p to **41, 41, 41, 39, 40** respectively, including at least **40, 40, 40, 37, 38** primes above 292. Neither using 1117 in the bound nor saturating it asserts its actual occurrence. Team Existence independently checked the prime masks, all rank arithmetic and the self-output position.

The literature scout verified the dimension-3/2 use of [Tao–Teräväinen, Lemma 3.2](https://arxiv.org/pdf/2109.06291#page=12), and identified a [previous explicit specialized shifted sieve](../prime-block-obstructions/neighbor-seven-euler.md) in an E2-derived equation. The present contribution is the fixed even-E nonsquare real-character specialization for the unique odd input as it varies. No external priority claim is made.
