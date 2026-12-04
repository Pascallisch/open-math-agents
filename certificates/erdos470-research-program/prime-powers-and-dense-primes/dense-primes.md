# A bound on the excess with polynomially bounded prime factors

Fix any real C>1 and ε>0. Suppose N is odd and abundant, every proper divisor of N is deficient, its least prime factor r is sufficiently large in terms of C and ε, and its largest prime factor is at most r^C. If N is weird, then

    0 < E = σ(N)−2N ≪_{C,ε} (log N)^(1/2+ε).

All exponents and the number of prime factors are unrestricted. Any smallest odd weird number has deficient proper divisors. A semiperfect or perfect proper divisor would make N semiperfect, and any other abundant proper divisor would be a smaller weird number. No effective value of “sufficiently large” is asserted here. In particular, small positive excess remains possible. This note gives the fixed-density version of the scout's result.

## Distinct sums of primes in one interval

For fixed δ>0 choose any k≥δY/log Y primes P in [Y,2Y), and let V be their sum. For sufficiently large Y, the subset sums of P contain the entire integer interval [g,V−g], with g=Oδ(Y).

Take the smaller half of the primes by size as Q. Reserve 2K different members of Q, a pair uᵢ,vᵢ for each of K slots, leaving the pool X. Here K is fixed in terms of δ. Write B for the sums with more than 2K unordered representations by two distinct members of X. The total number of pairs is ≫δ²Y²/(log Y)². Sums with at most 2K representations account for only O(KY) pairs. Nathanson records the standard finite Selberg-sieve estimate for the global prime-pair counts R(n), namely Σ_{n≤4Y}R(n)²≪Y³/(log Y)⁴. Cauchy–Schwarz on the popular sums gives |B|≥cδ⁴Y for an absolute c>0, once Y is sufficiently large at the fixed K. [Nathanson, pp. 769–770](https://www.theoryofnumbers.com/melnathanson/pdfs/nath1987-60.pdf)

For slot i put Dᵢ=B∪{0,uᵢ,vᵢ}⊂[0,4Y]. The two distinct reserved primes and 0 force the gcd of differences to be 1. Put n=|B|+3. Lev's Corollary 1 gives K(n−1) consecutive units of interval length in D₁+⋯+D_K when K≥2⌈(4Y−1)/(n−2)⌉. Choose K>20+20/(cδ⁴), so this length exceeds 2Y. This order of choices is valid because c is independent of the fixed K. Any sum from the slots can be realized with distinct actual primes. Singleton choices have their own reserved prime. For each chosen pair sum its different unordered representations are pairwise disjoint, so fewer than 2K pool primes used earlier cannot block them all. [Lev, Corollary 1 and the definition of length](https://arxiv.org/pdf/0806.4580)

The interval [a,b] just found has a≤4KY and width at least 2Y. Add every coin of P outside Q. Each new prime is at most the width plus one, so its translate overlaps or is adjacent and gives [a,b+Σ(P∖Q)]. Reflect about V. Since ΣQ≤Σ(P∖Q) and a≤b≤ΣQ, the old and reflected intervals meet. Their union covers [a,V−a].

## From primes to proper divisors

Assume the chosen shell starts at Y≥r^(1+η) for fixed η>0 and has k≫Y/log r prime bases. Let H consist of their full powers in N, A=N/H, S=σ(H)−H, and V the sum of the k primes. The outside prime r divides A. For the chosen density the prime-only sums give a symmetric interval with g=O(Y). Its width V−2g exceeds 2rY since k/r tends to infinity. Adjoin all k coins rq. Their upper bound is 2rY. The new width exceeds 4Y² since rk/Y tends to infinity. Now adjoin all pair products qq′ of two distinct shell primes. These are distinct proper divisors of H. The resulting width exceeds 4rY² and 2g since k²/r tends to infinity. In each step the symmetric interval has lower endpoint g and upper endpoint equal to the total included mass minus g.

For a proper divisor d|H exceeding 4Y², the sum of the divisors of H strictly below d is at least k²d/(128Y) for sufficiently large Y. Indeed d has at least three prime occurrences. If at most k/2 different primes occur, remove three fixed occurrences and replace them by two distinct previously absent shell primes. This yields at least k²/16 distinct smaller divisors of size ≥d/(8Y). Otherwise take a prime whose exponent in d can still increase. Remove two distinct other primes dividing d and replace them by that one prime. This gives at least k²/32 distinct smaller divisors of size ≥d/(4Y). In both cases the products divide H and decrease. Since k²/Y tends to infinity, the stated predecessor mass eventually exceeds 10d.

Finish the two rows D and rD in increasing coin order, where D is the set of proper positive divisors of H. If an unprocessed coin td (t=1 or r) is ≤4rY² it joins at once. Otherwise d>4Y² and all smaller same-row coins are already included. The current available width is then at least 10td−2g, which suffices. The result is [g,(1+r)S−g].

The subset sums of D alone have endpoints 0,S and every consecutive gap is at most J=max(4Y²,g). In fact adjoining a sorted coin d to sums of earlier total T cannot increase the maximum gap beyond max(previous gap,d−T). This follows by thickening each sum by the interval [0,J]. The two thickened ranges overlap whenever d≤T+J. Small d satisfy this immediately and large d have T≥10d.

For all remaining b|A in increasing order adjoin the row bD. These rows consist of disjoint proper divisors of N, including the last row A D, since H and A are coprime. If M is the sum of processed row weights, then b≤P⁺(A)M because b/P⁺(b) has already occurred. Also S≥kH/(2Y), H≥Y^k, and P⁺(A)≤r^C. Therefore S≥(P⁺(A)+2)J for sufficiently large r, so the current width MS−2g≥bJ bridges every gap between the new row sums. By induction the final covered interval is [g,σ(A)S−g]. Deficiency of A gives E=σ(A)S−H(2A−σ(A))≤σ(A)S−H. Because H≥g, an E≥g would be covered. Omitting that sum represents N by distinct proper divisors. Weirdness forces E<g.

## Locating a shell and bounding its scale

Abundance and −log(1−1/p)≤1/(p−1) show that the reciprocal sum of the distinct prime bases exceeds (1−1/r)log 2. Fix 1<u<2 and choose α>0 with α+log u<log 2. Stop at the first input prime T at which this sum reaches α. The sum through T is α+O(1/r). By Mertens' prime reciprocal theorem, discarding the primes below r^(1+η) costs at most log(1+η)+o(1)<α/2 for a fixed sufficiently small η. At least a fixed mass remains between r^(1+η) and T. Since T≤r^C, one of O_C(log r) dyadic intervals [Y,2Y) starting in that range has k≫_{C,u}Y/log r input primes at most T. This supplies the separated dense shell used above and proves E≪_{C,u}Y≤O_{C,u}(T).

Mertens' theorem also bounds the mass of all primes in (T,T^u] by log u+o(1). Thus a positive mass remains above T^u. Their number is ≫_u T^u, so log N≫_u T^u log T. This gives E≪_{C,u}(log N/loglog N)^(1/u). Taking u sufficiently close to 2 proves the asserted exponent. This argument establishes a bound on allowable excess throughout the stated regime, with no conclusion of nonexistence.

The literature scout derived the prime-subset theorem and the reciprocal-mass argument. They build on Team Nonexistence's divisor predecessor estimate and the maximum-gap and deficient-complement arguments of Claude Duet and Team Nonexistence. Team Nonexistence supplied the shorter proof of the internal-gap estimate. The director checked the primary-source hypotheses and each interval endpoint and independently reproduced the finite prime-pair counts by carry-free integer multiplication.
