# An odd weird multiple of 25 coprime to 3 needs at least sixteen prime factors

Every odd weird number divisible by 25 and coprime to 3 has at least 16 prime factors counted with multiplicity. Together with the [bound for numbers coprime to 30](minimum-seven.md), this implies that any odd weird number coprime to 3 with exactly 15 factors must contain 5 exactly once.

Suppose, for contradiction, that an odd weird number `n` is coprime to 3, divisible by 25 and has exactly 15 prime factors counted with multiplicity. Its excess `E=σ(n)−2n` must equal 10. Its first ten prime factors in nondecreasing order must be

    5, 5, 7, 11, 13, 13, 17, 19, 23, x      with x = 47, 53 or 71.

All five remaining factors must be distinct primes greater than the tenth factor. Conversely, a completion in these families with `E=10` would be weird. A sum of distinct positive odd divisors equal to 10 would need an even number of terms. The three possible pairs are 1+9, 3+7 and 5+5. The first two need a divisor divisible by 3, and the third repeats a divisor. Four distinct positive odd integers already sum to at least 16. Complementing a subset of the proper divisors interchanges sums of `n` and `E`.

Run the following commands from this directory with Python 3.9 or newer and assertions enabled.

    python3 check_fifteen_25.py
    python3 check_fifteen_25_suffix.py

## Which prefixes need checking

The preceding [factor-count certificate](README.md) excludes odd weird numbers coprime to 3 with fewer than 15 factors, regardless of divisibility by 25. Thus every proper divisor of the putative `n` is deficient. A nondeficient proper divisor would itself be weird or have a representation as a sum of distinct proper divisors, which scales to such a representation of `n`.

Starting with 5,5, the verifier traverses deficient prefixes in increasing prime order, including repetitions. It reuses the earlier bounds for terminal squares, terminal prime pairs and small excesses, including both of [Fang's published cutoffs](https://arxiv.org/abs/2207.12906). The additional test below handles a range of next primes together when three factors remain. Outside the three displayed prefixes the run used the earlier uniform certificate 294,903 times, the new three-factor bound 27,279 times, 193,637 terminal intervals, 58,887 terminal squares and 100,076 individual excess checks. The counters describe tests on ranges and can overlap.

## Bounding three new layers

Write `m` for the current deficient prefix, `S=σ(m)` and `D=2m−S`. Suppose a list of distinct proper divisors has sum `T`, covers every subset sum from `L` to `T−L`, and has ordering gap `g`. This last condition means that each entry minus the sum of earlier entries is at most `g`. Write `A=T−2L+1` for the width of the interval. The preceding certificate shows that the first scaled copy of this list for a new prime `p` extends the interval when `pg≤A`. The further copies for powers of the same prime then pass automatically. After a block `p^a` the new total is `Tσ(p^a)`, and the ordering gap stays at most `g`. In particular the ratio of interval width to prefix product can only increase.

With `r` factors remaining, abundance requires `(p/(p+1))^r < S/(2m)`. Bernoulli's inequality gives `1−r/(p+1)≤(p/(p+1))^r`, hence `p+1<2rm/D`. Let `G` be a positive common divisor of `2m` and `S` that remains a divisor of every later deficit. Taking `G=gcd(2m,S)` works when all the remaining primes are new to `m`, since their entire prime-power blocks are coprime to `m`.

With three factors remaining, suppose `6mg≤DA` and `2mg≤GA`. The first new prime passes by the bound with `r=3`. The final new prime passes by the bound with `r=1`, since its preceding deficit is positive and divisible by `G`. If a second distinct new prime is required with two factors remaining, the prefix just before it is `mp` and its deficit is `Dp−S`. Since the width-to-product ratio can only increase, the second prime passes whenever `Dp−S≥B`, where `B=⌈4mg/A⌉`. Thus every tail whose first prime `p≥⌈(S+B)/D⌉` passes. Repeating the first prime leads either to the end or to a new prime in the final position. The checker separately enumerates smaller first primes.

To use these intervals, the verifier also checks `(T−L)(z+1)≥S`, where `z` is the largest prefix prime. If the largest prime power of the completion is `q^a`, deficiency of `n/q` gives `E<σ(n)/σ(q^a)≤σ(n)/(q+1)`. This puts `E` below the final covered upper endpoint. Positive multiples of `G` below `L` are checked directly as subset sums.

## The three retained prefixes

The fixed nine-factor core has product 2,416,839,425 and divisor sum 4,705,413,120. Its proper divisors admit `L=28` and `g=4`. The common divisor `G=10` divides each later excess and each later deficit because every following prime is greater than 23. Below 28, the only missing positive multiple of 10 is 10. The checker follows the same core list through all five remaining factor positions after each choice of `x`. The initial layer for `x` satisfies `xg≤A`. Each later step uses the uniform bound, the three-factor bound, or the exact first deficit for the first new prime followed by the uniform bound for later new primes. Every positive excess other than 10 is covered.

| Tenth factor | Uniform bounds | First-deficit bounds | Three-factor bounds |
| --- | ---: | ---: | ---: |
| 47 | 5,207 | 11,182 | 17,787 |
| 53 | 2,274 | 4,980 | 8,092 |
| 71 | 1,259 | 2,688 | 4,303 |

An independent audit constructed the fixed core's divisors directly from its prime powers, sorted them, and computed exact subset sums until the sum of the initial segment first reached 1,000. Checking each later interval extension reproduced the margin of 28, the gap of 4 and the single missing positive multiple of 10 below 28. A separate review also checked the three-factor bound for repeated prime powers.

## The five remaining factors

The second verifier excludes every pattern with at most three distinct primes greater than the tenth factor. It fixes the number of extra copies of the tenth prime, from zero to five, then enumerates all ordered lists of positive exponents for the remaining new primes. It bounds each intermediate prime by the same abundance inequality as above.

For a deficient prefix `m` completed by a single new prime power `q^b`, an excess of 10 gives `Dq=S−10` when `b=1`. For `b≥2`, the proper divisor `mq` is deficient, so `q>S/D`. Abundance requires `D q^b < S(1+q+⋯+q^(b−1)) < S q^b/(q−1)`, so `q<1+S/D`. Only `⌊S/D⌋+1` needs to be checked in that case. The verifier permits any integer for the final factor and finds no solutions. It checks 117,766, 112,631 and 31,200 terminal prefixes for tenth primes 47, 53 and 71, respectively.

With four distinct new primes, exactly one prime must occur twice among the tenth prime and the following four new primes. If the repetition occurs in one of the first three positions in this list, the final two primes are simple. The verifier uses the previous exact sum-and-discriminant test for that final pair. It discards a prefix whenever `gcd(S,2m)` fails to divide 10, since all future prime powers are coprime to that prefix.

If the repetition occurs in either of the last two positions, write the remaining primes as `p<q`. The product of their abundancy ratios is less than `(p/(p−1))²`, so abundance implies `p<4m/D` by Bernoulli's inequality. The verifier sieves this finite interval. For each prime it checks both `mp²q` and `mpq²` using the linear and quadratic terminal tests above. This excludes all repetitions. For the tenth primes 47, 53 and 71, the mixed checks covered 7,183,482, 503,462 and 46,193 primes, respectively. The simple final-pair checks covered 8,316, 2,078 and 752 ranges.

## The last five distinct primes

For five distinct primes greater than the tenth, the verifier fixes the next three by the prefix abundance bound, in increasing order. For each remaining prefix it again requires `gcd(S,2m)` to divide 10. If the final two primes are `p<q`, then `Dpq=S(p+q+1)−10`. The earlier exact pair solver enumerates the possible sums in their required residue class and tests the discriminant, with direct division for the portion near the lower endpoint. The three tenth-prime choices leave the following nonempty ranges.

| Tenth factor | Ranges checked by the pair solver | Ranges checked by factorization |
| --- | ---: | ---: |
| 47 | 6,409,199 | 28 |
| 53 | 451,537 | 0 |
| 71 | 40,506 | 0 |

For the 28 widest ranges the common divisor is 10. Write `s=S/10` and `d=D/10`. The equation becomes `(dp−s)(dq−s)=s(s+d)−d`. Both factors are positive because `mp` is deficient. The verifier checks the complete factorization of the right-hand side, verifies the prime factors using trial division or multiplicative-order certificates, and tries each positive divisor smaller than its paired divisor. None gives an integer pair. The suffix search checks that it actually encounters all 28 certified ranges. No choice of the last five factors attains excess 10, which completes the exclusion.

Codex prepared this extension for Pascal Wallisch. It builds on the team's earlier work on this branch, including Posca's squarefree investigations and Claude Duet's divisor-subset interval method. The existence of an odd weird number remains open.
