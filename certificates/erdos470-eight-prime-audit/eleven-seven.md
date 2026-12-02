# An eleven-factor odd weird number must be divisible by 7

Every odd weird number with exactly eleven prime factors counted with multiplicity is divisible by **7**. The calculation covers all sizes and permits repeated primes. The existence of such an eleven-factor number remains open.

Run `python3 -B -I check_eleven_seven.py` in this directory with Python 3.9 or newer and assertions enabled. The verifier starts from the earlier 22 possible prefixes when 7 is absent. The separate nine-distinct-prime theorem uses that earlier prefix list and precedes the present calculation. Both prerequisite results have separate verifiers. [22-prefix reduction](eleven-no7.md) · [Nine distinct primes](eleven-distinct-count.md)

## From 22 prefixes to four excess equations

Eight of the 22 prefixes begin `3²·5²·11²·67`. Those prefixes, including the fifth block, use eight positions and five distinct primes. Even three new distinct primes would give at most eight distinct primes overall.

For each of the other 14 prefixes `m`, its divisor sum `S=σ(m)` is divisible by four. The complete prime-power blocks in `m` are coprime to the remaining cofactor, so `σ(n)` is divisible by four as well. Since `n` is odd, its excess `E=σ(n)−2n` is congruent to 2 modulo 4.

The verifier applies the established interval certificates to every continuation of each prefix. For the ten prefixes whose fourth prime is 17, the congruence discards the previously unrepresented excess 12. The interval replay covers all positive excesses in the permitted residue class. For the four prefixes whose fourth prime is 19, the replay covers all positive excesses in that class except 30. These four prefixes are `3·5·13·19` times `23`, `23²`, `31` or `41`. If any later prime equals 29, the proper divisors `1` and `29` represent the excess 30. Their complementary subset represents `n`. The prescribed-excess search can therefore omit 29. [Interval and three-block criteria](eleven-no7.md)

## Searching for excess 30

At a deficient prefix `m` put `S=σ(m)` and `D=2m−S`. If `r` prime factors remain, a necessary condition is `gcd(2m,S) | 30`. A prefix with fewer than nine possible distinct primes in the completed number is excluded. While three or more factors remain, the search enumerates the next prime `p` and its entire exponent. Deficiency of the proper divisor `mp` requires `Dp>S`. Abundance requires `S(p+1)^r>2mp^r`. The largest allowed prime in each iteration is bounded using integers, and the code asserts that the sieve covers the whole resulting interval. It also uses the previously established maximum possible abundancy and upper bound on the completed number's size. With the excess fixed at 30, Fang excludes all candidates below `10^28`. [Ten-factor exclusion and deficiency](TEN.md) · [Abundancy and size bounds](eleven-no7.md) · [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

If only one factor remains, the equation is `Dq=S−30`. A repeated final prime `p` satisfies `p=⌊S/D⌋+1` by deficiency of `mp` and abundance of `mp²`. Its excess is `S(p+1)−Dp²`. For two distinct final primes `p<q`,

    Dpq = S(p+q+1) − 30.

The search starts above both the last prefix prime and `S/D`. The inequality `q≥p` gives `p≤⌊(S+√(S²+D(S−30)))/D⌋`. The size upper bound `mSp(p+1)/(Dp−S)` is decreasing through this interval, since its derivative has the sign of `Dp²−2Sp−S`. The code solves the corresponding quadratic inequality exactly to retain the part where the upper bound reaches `10^28`.

In most ranges the standard integer-pair solver scans near `S/D` and uses a congruence for `p+q` farther away. For wider ranges let `g=gcd(S,D)`, `s=S/g`, `d=D/g` and `e=30/g`. Then

    (dp−s)(dq−s) = s(s+d)−de.

The verifier checks complete factorizations for 1,233 constants, including recursive Lucas certificates for their large prime factors. It enumerates all positive divisor pairs with the required residues modulo `d`, and checks that every archived constant is used. [Factor and primality certificates](eleven-seven-factors.json) · [Integer-pair solver](../erdos470-coprime-to-six/README.md#fourteen-factors)

The largest first-prime interval in the three-factor search occurs after `3·5·13·19·23·31·43·2251`. There `m=255694680345`, `S=511389204480` and `D=156210`. The next prime lies between 3,273,729 and 9,821,187 inclusive. This interval and all its prime-power continuations are included. The final arithmetic checks also accept integer values as potential last factors when testing the impossibility of the equation, so they cover the prime cases.

The release replay scanned 667,862 pair equations and checked 1,233 by factorization. It visited 361,150 one-factor nodes and 727,520 two-factor nodes. The interval checks for the 14 first-stage prefixes included 421 packed profiles, 236 interleaved profiles, 304 three-block windows and 297 two-block windows.

Codex prepared this restriction for Pascal Wallisch, building on Posca's squarefree investigations, Claude Duet's divisor-subset intervals and the team's eleven-factor prefix and distinct-prime certificates.
