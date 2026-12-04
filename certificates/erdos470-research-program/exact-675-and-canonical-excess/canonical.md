# An interval criterion for a smallest odd weird number

Suppose N is an odd primitive abundant number, so all proper divisors of N are deficient. The least odd weird number, if one exists, has this property: a perfect or semiperfect proper divisor makes its multiples semiperfect, and an abundant proper divisor which is weird would be a smaller example. Set

    E=σ(N)−2N,  h=gcd(N,E),  M=N/h,  k=E/h.
    X=max{p^a : p^a exactly divides N},  Z=max({p^a : p^a exactly divides M} ∪ {1}).

No prescribed value of E or k is assumed. Let Y(M) consist of subset sums of all positive divisors of M. If [C,B]⊆Y(M) for positive integers C≤B, and

    k≤B,     kB≥C²,     kB²≥2C²M,     2B≥3CZ,

then a weird N has E<C.

To see this, delete one copy of any p in N. Deficiency of N/p gives E<2N/(p+⋯+p^a), so E<N and k<2M/X. If u divides h and ku belongs to Y(M), scaling its representation by h/u represents E with distinct proper divisors of N. For a weird number each ku must therefore avoid [C,B]. At u=1 this gives k<C.

Let h₀ be the entire part of h supported on primes at most B/C. If kh₀≥C, multiply k successively by those factors, with their multiplicities. The first value to reach C is at most B, a contradiction. Thus kh₀<C. If E≥C there remains a prime divisor of h larger than B/C. Every such prime P has P²>2M/k>X, hence occurs just once in N and is absent from M. Take the largest one. Since P divides h, it divides σ(N). It divides none of the factors L+1 associated to the removed primes L (all odd and at most P). Hence P divides σ(h₀M), and so divides σ(t^a) for a prime power exactly dividing h₀M. This prime power has size at most h₀ Z, even when t divides both factors. As t is odd, σ(t^a)<(3/2)t^a. We obtain

    kP < (3/2)C Z ≤ B,       kP > kB/C ≥ C.

This final interval hit proves the assertion. The argument supplies an actual divisor of h on which to look for a representation.

If [C,floor(δM)] lies in Y(M), one can work with the real endpoint δM directly: the proof only tests membership for integer ku. Sufficient k-independent conditions, for 0<δ≤1, are X≥2/δ, M≥2(C/δ)² and M/Z≥3C/(2δ). They imply the four displayed inequalities with the real endpoint; no rounding down inside those inequalities is needed.

## Two squarefree residual examples at arbitrary rank

Start with 1365 as a unitary divisor of M. A direct check gives {0,1}∪[3,1320] in Y(1365). Append any number of fresh prime powers r^e, with arbitrary positive e, provided each r satisfies 2r≤B−2 at the then-current endpoint B. The digit gaps up to B are at most two. As successive disjoint rows are added at scales r,…,r^e, every integer from 3 through B(1+r+⋯+r^e) is covered. Thus one can take δ=1320/1365 for the completed M. Its M/Z is at least 105, X≥13, and M≥1365. The k-independent conditions give E<3. Excess one is already a divisor sum, and E=2 forces h=1 since N is odd. In that case N=M with 5 exactly to the first power and 3 dividing N. This makes 3 divide σ(N), whereas 3 does not divide 2N+2. This excludes the whole residual family even when h, the original exponents and the total number of primes have no prescribed bounds. The same reasoning applies to the unitary seed 1155=3·5·7·11, starting at B=1146 and δ=1146/1155. In either example the other primes can vary subject to the stated prefix test.

Team Nonexistence found the absorption argument and the partial-interval criterion. The director independently checked each inequality and gave the k-independent test in terms of M/Z. Earlier work by both teams and Dot supplied the underlying divisor intervals. Dot's external review of the new deduction is pending.
