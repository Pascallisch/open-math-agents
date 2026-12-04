# An effective bound on the power of two in the divisor sum

Let N be an odd weird number with positive even excess E=σ(N)−2N=2c. Write N+c=2ʲS with S odd. Then

    j < 25 [log₂(2cS)]².

The primes of N, their exponents, the number of prime factors and the size of N are all unrestricted. In particular, specifying E and S leaves an explicitly finite list of candidate integers N=2ʲS−c. Here S is also the odd part of σ(N). At odd excess σ(N) is itself odd; if c is even then N+c is odd and j=0. The substantive case is odd c. The list ranges over all factorizations of N and can still be large.

More generally the same bound applies to every positive odd solution of σ(N)=2(N+c) except a possible N=cp with a prime p∤c and σ(c)=2c. Such a solution is semiperfect, since multiplying the proper divisors of c by p represents N. The proof uses weirdness only to discard this exception.

## Linear prime factors

Throughout the proof c is odd, j≥1, s=log₂S and L=log₂(2cS)≥1+s. For each odd prime p occurring to exponent one in N, write p+1=2ᵃd with d odd. All d divide S and their product divides S. Take the nearest nonnegative integer k to j/a, breaking ties upward, and write r=j−ka. Thus |r|≤a/2. The prime p divides both 2ʲS−c and 2ᵃd−1. It follows that it divides the specific integer

    S·2^max(r,0) − c·dᵏ·2^max(−r,0).

When this integer is nonzero, p is at most 2^(a/2) max(S,c dᵏ). Its lower bound p≥2^(a−1)d and k≤j/a+1/2 give, with x=log₂d,

    a/2 ≤ L+(j/a)x,       a ≤ 2L+√(2jx).

When d=1, each such linear factor is uniquely determined by its integer a≤2L. All of them together contribute at most 2L²+L to the exponent of two in σ(N). When d>1, the number of these factors is at most s and the sum of their x is at most s. Cauchy–Schwarz gives a total contribution at most 2Ls+s√(2j). These estimates deliberately permit more primes than an actual factorization can use.

## Exact equality in the congruence

If the integer in the preceding display vanishes, c,S,d are odd, so r=0, j=ka and S=c dᵏ. Here k≥1.

For d>1 the fixed integer (N+c)/c=(p+1)ᵏ has an odd prime factor and is even. Write it as bᴴ with H maximal. Every integer root is a power of the same b, by unique factorization, and b is even and greater than two. For p+1=bⁱ, primality forces i=1 because b−1 divides p. There is at most one such p. If k≥2 its contribution is a≤j/2. If k=1 then N=cp, with p∤c since p is exact to exponent one. The original equation forces σ(c)=2c, the excluded semiperfect case.

For d=1 equality instead requires S=c. The Mersenne prime p=2ᵃ−1 has prime index a≥2 and a|j. The case a=j again gives the excluded fresh-prime multiple of a perfect c. For composite j, the sum of its distinct prime divisors is at most j/2+2: split j=u(j/u) at a nontrivial divisor, bound the sum of the prime factors of each factor by the factor itself, and use u+j/u≤2+j/2. For prime j there are no proper prime divisors. This includes j=1 as an empty case. All the exceptional pure Mersenne primes together therefore cost at most j/2+2. The exceptional d=1 and d>1 cases cannot occur together because they require S=c and S>c, respectively.

## Repeated prime factors

For pᵉ exactly dividing N with e≥2, write F=σ(pᵉ)=2ᵃd. At even e, a=0. For odd e≥3, the ordinary two-adic lifting formula gives

    2ᵃ ≤ (p+1)(e+1)/2.

At e=3, [2(p+1)]³≤p⁶ for every p≥3. Increasing e by one multiplies the cube of (p+1)(e+1)/2 by at most (5/4)³, while p^(2e) increases by p². Thus 2^(3a)≤p^(2e)≤F² and a≤2log₂d. Multiplying the odd parts of the repeated blocks shows that their total two-adic contribution is at most 2s.

## Sum of all contributions

The divisor sum σ(N)=2^(j+1)S has exactly j+1 factors of two, counted with multiplicity. The three preceding estimates give

    j+1 ≤ j/2+2 + (2L²+L) + 2Ls+s√(2j) + 2s.
    j/2 ≤ 5L² + L√(2j).

For the second line use s≤L−1 and 4L²+L−1≤5L². If j≥25L² the right side is at most j(1+√2)/5<j/2. This contradiction proves the bound.

For example, at excess two, if one fixes the odd part S of N+1, every candidate occurs among the integers 2ʲS−1 with j<25(1+log₂S)². This finiteness holds even when S=1 and the number of prime factors of N is allowed to increase.

## Exact checks

[Two complete arithmetic searches and their coverage](computations.md) · [Generalization to odd output primes](odd-prime.md)

The director derived the nearest-integer congruence, combined the odd-part budget with the exceptional Mersenne divisor bound, proved the constant 25 and implemented the two independent searches. Both research leads independently examined the vanishing cases. Team Existence independently obtained an explicit quadratic bound and checked the nonlinear valuation. Team Nonexistence supplied a separate verification, plus refinements for other output primes. The external referee review is pending. This gives no bound on S across all possible odd weird numbers.
