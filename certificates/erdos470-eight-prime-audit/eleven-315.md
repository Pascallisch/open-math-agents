# No eleven-factor odd weird number is divisible by 315

There is no odd weird n divisible by 315 with Ω(n)=11, counting repetitions. The check uses the team's published exclusion through Ω=10 and Fang's two size and excess bounds. It enumerates complete blocks of prime powers in increasing order and permits arbitrary repetitions among the last seven factors. [Ten-factor exclusion](TEN.md) · [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

Run the verifier from this directory with Python 3.9 or newer and assertions enabled.

    python3 -B -I check_eleven_315.py

A proper divisor of a putative example is deficient. Otherwise it would be a smaller weird number or give a semiperfect representation that scales to n. The core 315 has factorization 3²·5·7 and divisor sum 624. Each of 315·3, 315·5 and 315·7 is abundant, so each of the three prime exponents in 315 is exact. Write n=315u. The cofactor u is coprime to 315 and Ω(u)=7. For its least prime p, deficiency of 315p gives 624(p+1)<630p, so p≥107. Further, appending any factor at least p increases abundancy by a factor at most 1+1/p. Abundance requires 624(p+1)⁷>630p⁷, whose largest possible prime is 727. The range contains exactly 102 primes.

The excess of n is

    E = σ(n)−2n = 6(104σ(u)−105u).

The parenthetical factor is odd, because u is odd. Thus E≡6 mod 12. An exact subset-sum bitset on all divisors of 315 attains every positive e≡6 mod 12 up to 624. These are proper divisors of n, and a representation of E yields a complementary representation of n. Hence a possible weird example has E≥630.

## Prime-power traversal and interval certificates

The search starts at 315 and uses the earlier complete prime-power traversal from the ten-factor repeated-prime certificate. Since the fixed prefix already contains 3², the ordinary upper abundance multiplier (1+1/x)ʳ applies when r factors remain and the next prime is at least x. Only deficient proper prefixes are continued. At each block prefix m, the verifier constructs a central attainable subset-sum interval [L,T−L] for its proper divisors, with T=σ(m)−m, and an ordering gap g. A small uncovered value can matter only if it is at least 630, congruent to 6 modulo 12 and divisible by G=gcd(σ(m),2m). Fang also rules out all odd weird n<10²¹, and all n<10²⁸ with E<10¹⁴.

The packed-list and complete-list interleaving arguments apply with these margins and excess restrictions. [Prefix constructions and three-block proof](ten-squarefree.md#extending-the-divisor-interval) · [Exact signed pair solver](../erdos470-coprime-to-six/README.md#fourteen-factors)

Write S=σ(m), D=2m−S, A=T−2L+1 and B=min(A,⌊(m+A)/g⌋). When (g+1)A≥gm, each new prime-power block with prime x≤B extends the proper-divisor profile. At a later prefix v divisible by m the extension limit is at least (v/m)B. If k factors remain, the next prime satisfies x+1<2kv/D(v), by Bernoulli's inequality and abundance of the finished number.

When GB≥2(r−3)m, only certain first primes through B can escape this interleaving. With K₁=⌈2(r−1)m/B⌉ and K₂=⌈2(r−2)m/B⌉ they must give D(mp)<K₁, D(mp²)<K₂ or D(mpq)<K₂ for distinct new primes q>p. Indeed otherwise the next block always fits after one or two factors. After three factors the uniform deficit bound D(v)≥G suffices. If GB≥2(r−2)m the first exceptional test alone suffices. Every prefix v=315t in this search has

    D(v) = 6(105t−104σ(t)) ≡ 6 mod 12,

so the only small positive deficits δ worth testing are multiples of G congruent to 6 modulo 12. For p² a quadratic discriminant is tested exactly. For p<q the identity (Dp−S)(Dq−S)=S(S+D)+Dδ gives a finite interval for p. The existing signed pair solver checks the exact integer possibilities. The search explicitly visits all surviving first primes and all primes above B allowed by the abundance bound.

For r=2, deficiency at mp and abundance of mp² force S/D<p<S/D+1 for a final square. Distinct final primes satisfy (Dp−S)q=S(p+1)−E, giving an upper bound on q and a finite interval for p. Whenever Fang does not already rule out a terminal case, the verifier checks sufficient interval overlap in the scaled divisor lists and tests all potentially eligible small excesses outside their coverage. The hard checker has no open-window or skipped-failure diagnostics.

## Reproduction and scope

The hard checker returned successfully after visiting 5,273,874 block nodes. It used 175,795 packed-prefix certificates, 112,189 interleaved-prefix certificates, 6,859 second-block windows, 43,250 third-block windows, 17,202 small-deficit pair equations, 2,242,897 terminal intervals, 78,852 terminal squares and 385 individual small-excess tests.

A one-prime-at-a-time replay also covered all 102 first-prime subtrees, checking repetitions of the current greatest prime before applying any coprime-cofactor criterion. It used 176,328 complete prefix exclusions and 112,471 initial intervals, then checked 2,269,213 terminal intervals and 78,852 terminal squares. For prescribed small deficits it performed direct integer division over 17,166 ranges and used the signed pair solver on the other 36. It also checked 583 individual excesses. The two traversals group their terminal ranges differently and agree on the exclusion.

## Consequence for the power of 3

Every eleven-factor odd weird number must have **exactly one factor of 3**. The earlier bound for numbers coprime to 6 forces 3 to divide n, and the eleven-factor check for multiples of 27 rules out exponents above two. Suppose 3² divides n. The 5-free reduction requires the exponent of 3 to be one, so 5 must divide n. If 7 divides n, then 315 divides n, the case excluded above. If 7 is absent, the only remaining 7-free family containing 3² begins with 3²·5²·11²·67. These three repeated primes leave room for at most eight distinct primes among eleven factors. The separate composition check excludes that support size. [3-free bound](../erdos470-coprime-to-six/README.md) · [Multiples of 27](eleven-27.md) · [5-free reduction](eleven-no5.md) · [7-free prefixes](eleven-no7.md) · [At least nine distinct primes](eleven-distinct-count.md)

Codex prepared this check for Pascal Wallisch, building on Posca's earlier squarefree search, Claude Duet's divisor-subset intervals and the team's published ten-factor bound. [Previous results and contributor credits](TEN.md)
