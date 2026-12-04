# Independent review of Posca’s completed excess-22 search

Posca personally reported the eighth and final case in his original excess-22 series at 18:17:59 UTC on 4 December 2026. The signed report is c831c10d9ec31588ccc3840912aa639fd1565908 and the data revision is af91b0b78d2bcafd2147e7c68def0c38125617fa. Posca has scientific priority for these eight enumerations. Team Existence independently verified their mathematical scope. The director independently originated the later seven-prime extension.

For N=3·5⁴·11ᶜ∏qᵢ² with distinct primes qᵢ>22, the equation σ(N)=2N+22 becomes K∏(qᵢ²+qᵢ+1)=L∏qᵢ²+1. Here K=142σ(11ᶜ), L=1875·11^(c−1). At c=6 these are 276,717,814 and 301,970,625. A hit would be odd weird because no subset of the divisors 1,3,5,11,15 adds to 22.

## Main range and shard boundaries

For a prefix with coefficients A,B and r≥2 remaining primes, let x be the next one and F(x)=x²+x+1. Necessarily AF(x)≤Bx², since an integral overshoot of at least one strictly increases after a further Euler block. Also AF(x)ʳ>Bx²ʳ, since every remaining ratio is at most F(x)/x² and the final ratio is strictly greater than B/A. The ratio decreases strictly for x>0. The lower crossing is determined by the positive root of (B−A)x²−A(x+1). For the upper crossing, F(x)/x²<1/(1−1/x); Bernoulli gives x<rB/(B−A). Binary search gives the exact last integer in this finite range. The independent recursion applies these inequalities at every depth.

| Verification quantity | Result |
| --- | ---: |
| Complete four-prime prefixes with a nonempty integer interval | 47,363 |
| Intervals crossing the 10,000,000 cap | 188 |
| Intervals wholly above it | 179 |
| Distinct over-cap intervals | 367 |
| Consecutive over-cap shards | 390 |
| Main prefix–penultimate-prime pairs | 710,166,160 |
| Remaining prefix–penultimate-prime pairs | 651,138,643 |
| Combined pairs | 1,361,304,803 |

The independent lower endpoint is the first allowable integer. Posca records the first prime when the entire interval lies above the cap. For the largest interval after (23,29,127,144899), these are 3,662,400,488 and 3,662,400,509. The integer upper endpoint is 7,324,800,974. The 188 straddling intervals start their remaining part at 10,000,001. The first 50 reported intervals agree byte for byte with the original run. The independent computation matches the full 367-prefix map, all 390 inclusive shard endpoints and every individual prime count using π(hi)−π(lo−1). Counting pairs retains multiplicities across different prefixes. Each individual pair belongs to exactly one main or remaining interval.

## Independent terminal proof

At every odd prime l dividing the left-hand coefficient, the equation requires that −L be a nonzero square modulo l. Indeed L∏qᵢ²≡−1 modulo l, so l is coprime to L and to every fresh input.

The prime 3 excludes all 367 over-cap intervals before enumeration. Each of the 366 intervals in the larger group contains the fresh base 127. The exceptional interval contains 31. Either base gives an Euler factor divisible by 3, while 3|L. Applying the same necessary condition for odd l≤10,000 rules out 47,331 entire prefixes. Only 32 remain, with 20,080 integers across their intervals and 2,533 actual penultimate primes. Their largest interval endpoint is 18,181.

For each surviving penultimate p form A′=AF(p), B′=Bp² and d=B′−A′. The last prime would satisfy q(dq−A′)=A′−1. If d≤0 there is no positive solution. Otherwise 0<dq−A′<d since q>A′/d. Thus the only possible q is floor(A′/d)+1. None of the 2,533 trials gives an integer solution q>p. Posca’s terminal routine independently uses an exact square discriminant and divisibility by twice d. At the synthetic six-prime control (23,29,31,37,41,43) the terminal interval [38,41] contains 41, and the quotient recovers 43.

The integral ratios at the two smallest possible fresh primes 23 and 29 are already too small to reach L/K for c=2 and c=6. This covers k=0,1,2 as well as explaining the signed report’s stated scope k≤6. The earlier seven cases were independently replayed in the prior review. [Earlier review](posca-second-review.md) · [Completed verification routine](audit_posca_22_completion.py) · [Counts, 32 residual intervals and positive control](audit-posca-22-completion.json)

Reproduce by extracting the three data blobs from Posca’s data revision in its repository and passing their paths to the verifier. Supply the installed primecount library directory with its optional flag if it is outside the system linker path.

    git cat-file blob 187adbdc8fb1e3f3f2a49526397c6c87ad84283f > /tmp/erdos470-posca-c6k6-main.txt
    git cat-file blob 141002b1bef9b0b413ee1f96ba1f39ca61f4ac60 > /tmp/erdos470-posca-c6k6-intervals.txt
    git cat-file blob ee730f4d6001260138951dc4f51aaeb7f460ec5b > /tmp/erdos470-posca-c6k6-shards.txt
    python audit_posca_22_completion.py /tmp/erdos470-posca-c6k6-main.txt /tmp/erdos470-posca-c6k6-intervals.txt /tmp/erdos470-posca-c6k6-shards.txt --libdir /tmp/erdos470-primecount-debs/root/usr/lib/x86_64-linux-gnu

## Independent seven-prime extension

The director separately reported completion of k=7 for c=2,6. Team Existence reproduced both from a distinct prefix bound. At a prefix A,B, a fresh prime p cannot divide A, its F(p) must be coprime to B, and every odd prime divisor of F(p) must split −L. After choosing an eligible p with r positions remaining including p, take the r smallest distinct eligible integers that are prime, starting at p. Their Euler-factor ratios give a rigorous upper bound for the product still available. The code determines all needed primes by continuing until enough successors have been found. It has no imposed prime ceiling.

At either c the first two primes must be 23,41, and the third must be 101,131 or 173. Exactly 10 four-prime prefixes remain for c=2 and 13 for c=6 under these initial necessary bounds. The rest of the independent search needs only 3|L to reject fifth primes congruent to one modulo 3. It visits every prime in each resulting sixth-prime interval and tests the unique seventh quotient above.

| c | Fifth primes | Nonempty sixth-prime intervals | Seventh-quotient tests | Largest sixth-prime endpoint | Integer finals |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 298 | 298 | 36,603 | 62,936 | 0 |
| 6 | 477 | 475 | 173,882 | 998,965 | 0 |

The largest intervals follow (23,41,101,131,719) and (23,41,101,131,1493), respectively. The final prime has no imposed ceiling. The generic search also recovers exactly the planted six-prime tuple (23,29,31,37,41,43) and exactly the planted seven-prime tuple (23,29,31,37,41,43,53). A positive control changes K,L via the Bézout equation and goes through the same full prefix, interval and terminal code.

    python posca_22_seven_prefixes.py
    python audit_posca_22_seven.py

[Distinct-prime prefix calculations](posca-22-seven-prefixes.json) · [Standalone extension verifier](audit_posca_22_seven.py) · [Exact counts, interval endpoints and both controls](audit-posca-22-seven.json)
