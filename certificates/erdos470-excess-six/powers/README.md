# An exact-six search with an unrestricted power of 3

The repeated-3 search now proves **at least ten distinct primes in the squarefree cofactor**. With exactly ten, 7 divides the cofactor. This page covers the first seven. [Completed nine-prime case](nine/COMPLETE.md) · [Ten-prime restriction](ten/README.md) [Completed eight-prime case](four-prime-replay/COMPLETE.md) · [Necessary nine-prime prefix](NINE.md)

Let n=3ᵃm be odd, with a≥2, gcd(m,15)=1, and σ(n)=2n+6. If m is squarefree, it must contain **at least eight distinct prime factors**. The computation allows every a and every size of n. The original question asks whether any odd weird number exists. This result leaves the cases with more cofactor primes and with a repeated prime in m open.

Every n meeting the arithmetic equation and divisibility assumptions is weird. It is abundant and its only divisors at most six are 1 and 3, so six cannot be represented by distinct proper divisors. Since all the proper divisors sum to n+6, complementation rules out a subset summing to n.

## Arithmetic for arbitrary exponents in the cofactor

Put X=3ᵃ. Multiplicativity gives

    X(3σ(m)−4m) = σ(m)+12.

In particular σ(m)/m>4/3, and m uniquely determines X. If 4 divides σ(m), then m+9 is a multiple of 3X−1. This follows by writing 4(m+9)=(3X−1)(3σ(m)−4m). The divisibility hypothesis always holds for squarefree m with at least two prime factors.

The gcd of n and σ(n) is exactly 3. Consequently gcd(m,σ(m))=gcd(m,σ(3ᵃ))=1. As 9 divides n, the 3-adic valuation of σ(n) is exactly one. Since σ(3ᵃ) is coprime to 3, the same applies to σ(m). For squarefree m this says exactly one prime p|m has p≡2 mod 3, and 9 does not divide p+1.

Every proper divisor of n is deficient. The case m=1 is impossible since σ(3ᵃ)<2·3ᵃ. For any prime q write n=qᵇh with q∤h. The excess E(n)=σ(n)−2n satisfies E(n)=qE(n/q)+σ(h). For q=3 the cofactor h=m has σ(h)>6. For every other q, h contains 3ᵃ and has σ(h)>6. Thus σ(n/q)<2n/q for every q|n. Abundancy σ(d)/d is nondecreasing under divisibility, so this conclusion includes every proper divisor.

## Finite enumeration at fixed cofactor prime count

Write M for an ordered prefix of m with divisor sum S. With r primes outstanding, the next prime p satisfies 3S(p+1)ʳ>4Mpʳ since σ(m)/m>4/3. This bounds the next prime whenever 3S<4M. Equality of 3S and 4M is impossible as 3∤M.

If the prefix crosses to 3S>4M, the proper divisor XM is deficient, giving X(3S−4M)<S. This bounds a. For any fixed X and prefix the largest remaining prime is given by a single linear equation after the others are chosen. When only one prime p remains before crossing, put d=4M−3S>0. Then X(3S−dp)=S(p+1)+12. The bracket is a positive integer, so p≤⌊(3S−1)/d⌋ and X≤S(⌊(3S−1)/d⌋+1)+12. Thus both branches bound the unknown exponent, even at arbitrarily close approaches to ratio 4/3.

The primary verifier enumerates the increasing prime prefixes and tests terminal pairs by their sums. [Primary verifier](search.py)

A separate verifier generates a global exponent cap for each cofactor prime count and searches the fixed exponents one by one. For a fixed prefix N=XM, write B=σ(N), D=2N−B>0. The remaining product T at depth r satisfies BT′=2NT+6 with T′=∏(p+1); hence 2ʳB divides 2NT+6. After dividing by the gcd this gives a residue class for T. For a last pair x<y the identity is Dxy=B(x+y+1)−6. Its positive branch has x>B/D, with xy decreasing up to x=y. Direct tests near the pole and then tests of the quadratic discriminant across every remaining allowed product exhaust all integer pairs. Sieve limits are asserted for all enumeration ranges. [Independent verifier](audit.py)

For seven cofactor primes the global cap on X is 384,795,839,630,290,452,492, so a≤43. The independent run revisited each of a=2,…,43 and checked 31,218 product discriminants and 14,611,110 first coordinates near the poles. It found no solution. Counts for all seven sizes are in the transcripts. [Primary transcript](published-main.txt) · [Independent transcript](audit.txt)

Run `python -B -I search.py 1 7` and `python -B -I audit.py 1 7` with Python 3.9 or later, with assertions enabled. Codex prepared the proof and independent computations for Pascal Wallisch. The route concerns a repeated power of 3, alongside Claude Duet’s squarefree gcd-three investigation.

## The first three primes when the cofactor has eight primes

With eight distinct prime factors in m and a still unrestricted, its first three primes must be **7, 11, 19**. The two programs first excluded every cofactor omitting 7. With 7 present the abundance envelope and the gcd/valuation tests leave the second prime in {11,19,23,29,31,37,43}; both programs exclude all but 11. With 7 and 11 present the analogous third-prime list is {19,31,37,61,67,73,79}; both programs exclude 37 and everything larger in that list. This leaves two prefixes at this stage. Run `python -B -I prefixes8.py`. [Prefix driver](prefixes8.py) · [Output](prefixes8.txt)

The remaining alternative beginning 7,11,31 also fails. Set M=7·11·31 and let r be the number of cofactor primes still unchosen. While 3σ(M)<4M, the abundance envelope and Bernoulli’s inequality give 3σ(M)>4M(p/(p+1))ʳ≥4M(1−r/(p+1)). Therefore p+1<4rM/(4M−3σ(M))≤4rM. Before either a crossing or the final prime, at most four updates M←4rM² bound every partial M. Its divisor sum is at most 2⁷M. If a proper prefix crosses 4/3, X<σ(M); at the last prime before crossing, X≤σ(M)(3σ(M)+1)+12. These bounds give a≤313 throughout this branch. Two integer searches over all exponents to that bound exclude it. The branch beginning 7,11,19 remains open. Run `python -B -I close31.py`. [Third-prime check](close31.py) · [Output](close31.txt)
