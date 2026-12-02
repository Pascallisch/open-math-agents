# Eleven total prime factors require at least ten distinct primes

Every odd weird number n with Ω(n)=11 has ω(n)≥10. Thus any repetition would have to consist of exactly one squared prime and nine other distinct primes. The earlier verifier excludes up to eight distinct primes. The calculation here covers exactly nine, allowing all positions of a cube or of two squares. A subsequent calculation rules out the single square as well. [Squarefreeness](eleven-squarefree.md) [Earlier distinct-prime bound](eleven-distinct-count.md)

Run `python3 -B -I check_eleven_nine_distinct.py` from this directory with Python 3.9 or later. The verifier tests all 36 combinations of a seed and an ordered list of remaining exponents. It completes 529,709 terminal interval checks and 94,087 small-excess equation checks. It also certifies 46,847 final prime powers using scaled divisor lists and 1,651 using the full profile.

## Which numbers are checked

A 5-free eleven-factor odd weird number would be squarefree. All eleven-factor candidates are divisible by 7. Their exponent of 3 is one. In the case containing 5 and 7 this last statement follows from the exclusion of multiples of 315 and the requirement that 3 divides n. A candidate with nine distinct primes thus begins with the complete blocks 3, 5ᵃ and 7ᵇ. Six more distinct primes remain and their positive exponents sum to 10−a−b. Necessarily a+b≤4. The six possible seeds have 21, 6, 1, 6, 1 and 1 ordered exponent lists, respectively, in the traversal's order. [5-free case](eleven-no5-mixed.md) · [Divisibility by 7](eleven-seven.md) · [Exclusion of 315](eleven-315.md) · [Eleven-factor reductions](ELEVEN.md)

The ten-factor result implies all proper divisors of a putative eleven-factor weird number are deficient. This permits the existing ordered-prime-power search to bound the next prime by 2hm/D, where m is a deficient prefix, D=2m−σ(m), and h is the number of new distinct primes still required. The exact geometric sums for the prescribed exponents further shorten the ranges. The program uses all positive even excesses and the existing eleven-factor terminal checks. [Ten-factor theorem](TEN.md) · [Ordered exponent traversal](ten-compositions.md) · [Terminal equations](eleven-no7.md)

## Reusing a divisor interval

Suppose the proper divisors of a prefix m have an ordering with gap g that attains every subset sum in [L,T−L], where T=σ(m)−m. Put A=T−2L+1. When (g+1)A≥gm, the full-block interleaving rule allows a new prime p through min(A,⌊(m+A)/g⌋) to be adjoined to its prescribed exponent with the same L and g. The verifier retains this interval for subsequent steps. If p≥L, all divisors below L are unchanged. Otherwise it computes their subset sums directly. When interleaving is unavailable it computes a profile from the new block list. [Proof of the interleaving rule](NINE.md)

There is an additional necessary condition for a positive excess e below L. Write n=mv, S=σ(m) and G=gcd(S,2m). The remaining primes are all larger than the last completed prime, and gcd(m,v)=1. Hence e/G ≡ −(2m/G)v modulo S/G, with gcd(2m/G,S/G)=1. Every prime dividing gcd(e/G,S/G) must therefore divide v. If that gcd has a prime factor at most the last completed prime, the excess is impossible. The verifier uses this test only on multiples of G. The other missing small excesses retain the earlier terminal or Fang checks. [Fang's exclusion bounds](https://arxiv.org/abs/2207.12906)

Codex prepared this certificate for Pascal Wallisch. It builds on the team's prime-power and divisor-subset investigations with Posca and Claude Duet. The existence of an odd weird number remains open.
