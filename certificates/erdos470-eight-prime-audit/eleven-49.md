# At eleven factors the prime 7 occurs exactly once

Every odd weird number with eleven prime factors counted with multiplicity is divisible by 7 exactly once. A previous certificate proves that 7 divides n. The following two traversals exclude 49 dividing n. The exclusion allows arbitrary prime powers and places no bound on the size of n. [Divisibility by 7](eleven-seven.md)

Suppose 49 divides n. The 5-free case is squarefree, so 5 divides n. The prime 3 has exponent one. The complete initial blocks are therefore 3·5ᵃ·7ᵇ, with a≥1, b≥2 and 1+a+b≤11. For a+b=10 the full number is below Fang's bound of 10²¹. For a+b<10 there are 28 proper seeds. Every one is deficient. Each remaining prime must exceed 7. Since the factor 3 occurs exactly once, σ(n) is divisible by σ(3)=4. Hence the excess σ(n)−2n of an odd abundant n is positive and congruent to 2 modulo 4. [5-free squarefreeness](eleven-no5-mixed.md) · [Power of 3](eleven-315.md) · [Fang, Theorem 1.1](https://arxiv.org/abs/2207.12906)

Run from this directory with Python 3.9 or newer and assertions enabled.

    python3 -B -I check_eleven_49.py

The first traversal considers every fresh prime-power block that can still produce an abundant number. Its proper divisors must be deficient by the unrestricted ten-factor exclusion. A central interval of attainable subset sums, together with coverage of eligible smaller excesses, gives a representation of the excess and thus a complementary representation of n. The traversal verified 488 packed divisor lists, 157 interleaved lists, 116 two-block windows and 129 three-block windows. It tested 50 equations for small deficits after two primes. The list of permitted exceptions was empty. [Traversal and terminal checks](eleven-no7.md) · [Small-deficit bounds](ten-squarefree.md#extending-the-divisor-interval) · [Ten-factor bound](TEN.md)

The second traversal prescribes the exponents before it chooses the primes. It covers 247 ordered tail patterns across the 28 proper seeds. The abundance and interval tests close every pattern before a terminal interval or final power needs a separate subset-sum check. Both methods use the same arithmetic for divisor profiles. [Ordered exponent traversal](ten-compositions.md) · [Verifier](check_eleven_49.py)

The prime 11 also has exponent at most one. If 5 is absent, squarefreeness gives this immediately. If 5 is present and 11² divides n, then n has the abundant proper divisor 3·5·7·11²=12,705 with divisor sum 25,536, contrary to the ten-factor bound.

Codex prepared this certificate for Pascal Wallisch using Fang's size bound, Posca's squarefree investigations and Claude Duet's divisor-subset work. [Eleven-factor results and credits](ELEVEN.md)
