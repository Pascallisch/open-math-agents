# Six forced prime factors at Ω(n) = 10

If an odd weird number has exactly ten prime factors counted with multiplicity, then

    n = 815634435 · p · q · r · s,
    815634431 ≤ p < q < r < s,
    815634435 = 3 · 5 · 7 · 11 · 547 · 1291.

In particular, `n > 3.609 × 10^44`. The four remaining factors are distinct primes. The earlier ten-factor results give squarefreeness, the factors 3, 5, 7 and 11, and excess `E=σ(n)−2n ≥ 3462` congruent to 6 or 30 modulo 36. The earlier exclusion through nine factors implies that all proper divisors of a ten-factor odd weird number are deficient. [Squarefreeness and the three-block certificate](ten-squarefree.md) · [Ten-factor excess](small-excess.md) · [Nine-factor exclusion](NINE.md)

Run `python3 -B -I check_ten_squarefree_prefix.py` from this directory with assertions enabled. Writing `1155=3·5·7·11`, its divisor sum is 2304. The first new prime `u` satisfies `2304(u+1)<2310u` by deficiency of `1155u`, hence `u>384`. If all six new primes are at least 2309, their combined abundancy is at most `(2310/2309)^6`, which leaves the number deficient. The verifier covers all 266 primes from 389 through 2297. It resolves 265 of those first primes in full. For first prime 547 it resolves every branch except second prime 1291. The program asserts that this exact prefix is retained once, with its divisor sum 1631268864 and four factors left. A second stage bounds the first of those four primes.

## A bound for small excesses

Let `m` be a deficient squarefree prefix with divisor sum `S`. Write `v` for the product of its `k` remaining distinct primes in increasing order and `z₁,…,zₖ₋₁` for the smallest `k−1` primes larger than the last prime in `m`. Set `K=∏zᵢ` and `J=∏(zᵢ+1)`. The `i`th prime of `v` is at least `zᵢ`. If two real factors `x,y≥z` are replaced by `z,xy/z`, their product stays fixed and their product after adding one to each increases by `(x−z)(y−z)/z`. Apply this to each of the first `k−1` factors and the last factor, which only increases during these replacements. This gives

    σ(mv) ≤ S J (v/K+1).

If `mv` is abundant and `H=2mK−SJ>0`, it follows that `mv < mSJK/H`. The code compares numerator and denominator as integers. If this upper bound is below `10^28`, Fang's Theorem 1.2 covers every excess below `10^14`. In particular, when the verified central interval of subset sums starts at a margin at most `10^14`, any smaller eligible excess left open by that interval is covered throughout this prefix. [Fang, Theorem 1.2](https://arxiv.org/abs/2207.12906)

For the other branches, the verifier uses the established interval and interleaving bounds. It enumerates the next prime once at every depth, so all six primes are distinct. It checks a range of primes together whenever the prefix interval or three-block bound applies. The exact final-pair identity `Dpq=S(p+q+1)−E`, with `D=2m−S`, checks eligible excesses outside a terminal subset-sum interval. All pruning inequalities and all exceptions are verified with integer arithmetic. [Three-block proof](ten-squarefree.md) · [Divisor intervals and final pairs](NINE.md)

Across the first-prime sweep, 134,472 packed-prefix checks, 94,478 interleaved-prefix checks and 276,156 three-block checks covered ranges of completions. The size bound allowed 4,136 profiles to use Fang for small holes. The remaining terminal work included 3,910 pair intervals and 48 eligible excess equations.

## First prime beyond the retained prefix

For `m=815634435`, the deficit `D=2m−σ(m)` and `G=gcd(σ(m),2m)` both equal 6. Deficiency of the proper divisor `mp` first gives `p>σ(m)/D=271878144`. The actual subset-sum profile has margin 3, gap 2 and width `A=m−11`. Its interleaving limit is `B=min(A,⌊(m+A)/2⌋)=m−11=815634424`. All eligible excesses exceed the margin.

If `p≤B`, its block fits the original profile. With four factors remaining initially, `GB≥2(4−2)m`, so the two-block criterion covers the rest unless the first deficit `Dp−σ(m)` is strictly below `⌈2(4−1)m/B⌉=7`. This deficit must be a positive multiple of 6. Setting it equal to 6 gives `p=(σ(m)+6)/6=271878145`, a multiple of 5. Therefore every possible `p` exceeds `B`. The first prime above it is `815634431=m−4`. In particular `n > m(m−4)⁴ > 3.609 × 10^44`. The executable checks the profile, empty exceptional-prime set and first prime explicitly. [Two-block interleaving criterion](ten-squarefree.md)

Codex prepared this certificate for Pascal Wallisch. It builds on Posca's squarefree investigations, Claude Duet's divisor-subset interval work and the team's nine- and ten-factor checks.
