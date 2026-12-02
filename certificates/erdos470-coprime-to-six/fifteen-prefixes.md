# Prime factors of an odd weird number coprime to 3 at fifteen factors

An odd weird number coprime to 3 with exactly 15 prime factors counted with multiplicity would have excess 10 and its first eleven factors, in nondecreasing order, would be

    5, 7, 11, 13, 13, 17, 19, 23, 29, 47, 211.

The remaining four factors are all greater than 211. Either all four are distinct or they have the form `p·q²·r` or `p·q·r²` for primes `p<q<r`. The smallest remaining prime occurs once and is at least 1,008,563. Every such number must exceed 10⁴⁰. Further computations put the smallest remaining prime below 3,100,000, and below 1,300,000 when one prime repeats. [Upper bounds on the twelfth prime](fifteen-tail-prime.md) The earlier bounds force 5 to occur once and force 7 to divide the number. [Exclusion of multiples of 25](fifteen-with-25.md) · [Bound for numbers coprime to 42](without-seven.md)

## Multiples of 49

When 5 occurs once and 49 divides the number, the sorted factors start with 5, 7, 7. Their product is 245 and their divisor sum is 342. The [fourteen-factor exclusion](README.md) shows that all proper divisors of the putative number must be deficient. The verifier starts at this single prefix with 12 factors remaining. It uses the [three-factor cutoff](fifteen-with-25.md), the earlier uniform interval certificate and exact terminal checks. Run the following commands from this directory with Python 3.9 or newer and assertions enabled.

    python3 check_fifteen_prefixes.py
    python3 check_fifteen_deficits.py
    python3 check_fifteen_tails.py

The run used 166,007 uniform prefix certificates, 2,026 three-factor cutoffs, 166,759 terminal interval checks, 54,094 terminal square checks and 109,379 individual excess checks. No prefix remained unresolved. A second run using the earlier search without the three-factor cutoff reached the same conclusion.

A separately implemented divisor-interval and final-pair search checked 468,192 distinct-final-prime ranges, 209,559 squares of a new prime and 208,586 repeated-prefix terminal-prime ranges beyond Fang's cutoffs. It needed 83,486 pair tests for excess 10 and 16 each for excesses 2 and 4. All 83,518 tests ruled out an odd integer pair.

## The factors 11 and 13

Suppose the sorted factorization begins 5, 7 with each prime occurring once. If 11 is absent, the next prime must be 13, 17, 19, 23, 29 or 31. The starting divisor sum is 48 and the product is 35. For a next prime at least `p`, the final abundancy is at most `(48/35)(1+1/p)^13`, a decreasing function of `p`. This bound is already below 2 at 37. Applying the same prefix verifier at each of the six eligible primes rules out the entire branch. Checking the prefix 5, 7, 11, 11 also excludes two or more copies of 11.

With the prefix 5, 7, 11 and each prime occurring once, omitting 13 would force the next prime to be 17, 19, 23, 29, 31 or 37. The analogous abundancy bound is below 2 at 41. The verifier excludes all six choices. The same test from the prefix 5, 7, 11, 13 excludes any new fifth prime. The candidates there run from 17 through 47, so 13 must occur at least twice. The following counts reproduce all four checks.

| Case | Uniform prefix checks | Three-factor cutoffs | Terminal intervals | Terminal squares | Individual excess checks |
| --- | ---: | ---: | ---: | ---: | ---: |
| 11 absent after 5, 7 | 1,850 | 53 | 197 | 20 | 0 |
| 11 repeated after 5, 7 | 10,945 | 2,919 | 2,701 | 636 | 202 |
| 13 absent after 5, 7, 11 | 9,562 | 39 | 4,613 | 797 | 65 |
| 13 occurs exactly once | 48,887 | 21,112 | 14,515 | 5,377 | 0 |

## The ninth prime and the excess

Starting at 5, 7, 11, 13, 13, the verifier traverses the deficient-prefix tree, stopping only at the nine-factor prefixes 5, 7, 11, 13, 13, 17, 19, 23, followed by 29 or 31. The other branches required 629,873 uniform prefix checks, 2,389 three-factor cutoffs, 640,427 terminal intervals, 205,531 terminal squares and 495,951 individual excess checks. An independent replay using separate divisor profiles and an odd-integer pair solver also identified just these two prefixes. It checked 884,336 terminal prefixes and eliminated all 292,243 remaining ranges at excess 10, along with 1,638 each at excesses 2 and 4.

To control the excess at either prefix, take the seven-factor core `b=5·7·11·13²·17·19`, with product 21,015,995 and divisor sum `S=37,946,880`. Its proper divisors have total `T=S−b`, margin `L=16` and ordering gap `g=4`, in the terminology of the [interval proof](fifteen-with-25.md). The only missing positive multiple of `gcd(2b,S)=10` below 16 is 10. Every later prime is larger than 19, so each later excess or deficit is divisible by 10. The first layer for 23 passes since `23g ≤ A`, where `A=T−2L+1`. The upper endpoint condition `(T−L)(19+1)≥S` also passes.

Suppose a later proper prefix `v` has `r` factors still to come and deficit `h=2v−σ(v)>0`. Abundance of the ultimate completion bounds its next prime by `p+1<2rv/h`. The width-to-product ratio of an extended list is at least `A/b`. Thus every new layer passes unless `hA<2rbg`. Repeated layers for a prime that already passed its first test pass automatically. The verifier eliminates all potential small positive deficits in this strict inequality at every remaining position after 23. Thus the initial interval extends to the end, and the only possible excess for a weird completion is 10.

For each position the second verifier tries all eligible positive multiples `h` of 10, every number of extra copies of 23 and every ordered exponent pattern for the other primes already adjoined. If a deficient prefix `m` is to reach the intermediate target `u`, then `σ(u)/u=2−h/u ≥ 2−h/m`. This and the abundance required of the final number bound the next prime. Write `s=σ(m)` and `d=2m−s`. A single final prime requires `dq=s+h`. For a final power `q^a` with `a≥2`, deficiency of `mq` gives `q>s/d`, while `dq^a=s(1+⋯+q^(a−1))+h` gives `d(q−1)<s+h`. For two distinct primes `p<q`, the equation is `(dp−s)(dq−s)=s(s+d)+dh`. The smaller factor bounds `p`, and the exact pair solver works with signed excess `−h`. No eligible small deficit occurred in 915 terminal power checks and 388 signed pair ranges.

## The last six slots after 29 or 31

When the ninth prime is 31, six factors remain. The last verifier enumerates the number of further copies of 31 and every ordered way to group the remaining positions into powers of new primes. At each prefix it requires positive deficit and checks that the common divisor of the divisor sum and twice the product divides 10. It bounds intermediate primes by abundance. Its last prime-power check uses the linear equation or the single possible higher-power base from the [excess-10 terminal argument](fifteen-with-25.md). It uses the exact pair solver when the final primes are distinct and simple.

All 3,589,357 final-pair ranges were excluded, together with 3,602,495 terminal power checks requiring a direct test. An independent replay obtained the same total of 3,589,357 pair ranges. It used divisor enumeration and exact prime-order certificates on its 17 widest windows. This eliminates the branch with ninth prime 31 and leaves the branch with ninth prime 29.

For ninth prime 29 the verifier uses the same traversal, including the possibilities that 29, 47 or 211 occur more than once. It retains precisely three patterns. In each, 29 occurs once and the next two prime powers are 47 and 211, each occurring once. Of the four remaining factors, either all are distinct or exactly one of the two largest distinct primes is repeated. The traversal counted 2,661,940 terminal power checks and 2,498,653 terminal pair ranges. No other branch attains excess 10.

A separate replay of the entire complement of the two simple primes 47 and 211 checked 2,430,502 terminal pair ranges and found no integer solution. An independent check then ruled out the four-slot exponent patterns `(4)`, `(1,3)`, `(2,2)`, `(3,1)` and `(2,1,1)` after 211. The three patterns displayed above remain open in this calculation.

## Lower bounds on the next prime and the number

The eleven fixed factors have product `m=139,013,220,150,805`, divisor sum `S=278,026,164,633,600` and deficit `D=275,668,010`. If `p` is the smallest remaining prime, deficiency of the proper divisor `mp` requires `Dp>S`. The smallest prime strictly above `S/D` is 1,008,563.

Write `u=n/m` and `A=(D+10)/S`. Since `u` is coprime to `m` and the excess is 10, we have `σ(u)/u=(2m+10/u)/S`. Expanding its prime-power product shows that the sum of the reciprocals of the distinct primes of `u` is at most `σ(u)/u−1≤A`. If all four primes are distinct, the arithmetic-geometric mean inequality gives `1/u≤A⁴/256`.

Otherwise let `x≥y≥z` be the reciprocals of its three distinct primes. The smallest prime occurs once, so `1/u≤xy²z`. Since `y≤(x+y)/2` and `xy≤((x+y)/2)²`, we have `xy²z≤((x+y)/2)³z`. For `t=x+y`, this is at most `t³(A−t)/8`, whose maximum on `0≤t≤A` is `27A⁴/2048` at `t=3A/4`. This larger bound also covers four distinct primes. Consequently

    n ≥ 2048 m S⁴ / (27(D+10)⁴) > 10⁴⁰.

The floor of the rational lower bound is 10,909,866,057,805,143,438,075,392,626,475,753,721,366. The verifier checks it with exact integer arithmetic.

Codex prepared this extension for Pascal Wallisch. It builds on Posca's squarefree investigations, Claude Duet's divisor-subset interval method and the team's earlier repeated-prime checks.
