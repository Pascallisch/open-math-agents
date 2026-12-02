# Necessary factors at eleven prime factors

Every odd weird number needs at least eleven prime factors counted with multiplicity. **At exactly eleven factors, all eleven primes are distinct and include 3, 7 and 11.** These checks cover numbers of all sizes. The existence of an eleven-factor example remains open. [Unrestricted lower bound](TEN.md) · [Power of 3](eleven-315.md) · [Power of 7](eleven-49.md) · [Squarefreeness](eleven-squarefree.md)

## When 5 is absent

An eleven-factor odd weird number with 5 absent exists if and only if there are four distinct primes p<q<r<s with 105,667≤p≤159,937 satisfying

    16,588,800 (p+1)(q+1)(r+1)(s+1) − 16,588,957 pqrs = 1.

Such a solution would give the actual example n=49,766,871·pqrs, where 49,766,871=3·7·11·17·19·23·29. It would be squarefree and exceed 6.4867 × 10³⁰. The requirement gcd(p+1,16,588,957)=1 leaves 2,821 possible first primes p. The tail product pqrs must be congruent to 1,530,501,707 modulo 1,592,524,800. The equation remains open.

1. A prime-power traversal forces the seven-prime prefix and the excess σ(n)−2n=6. Conversely, 1 and 3 are the only possible divisors at most 6 of an odd number missing 5. Their sum is 4, so no subset of proper divisors represents 6. Since all proper divisors together sum to n+6, none of their subsets can then represent n either. [Prefix, excess and converse](eleven-no5.md)
2. Exact terminal equations exclude possibilities with at most two distinct tail primes and the pattern p²qr. Complete factorizations and a direct enumeration exclude pq²r and pqr², the last possibilities for a repetition. [Terminal checks](eleven-no5-tails.md) · [Mixed multiplicity check](eleven-no5-mixed.md)
3. The product sieve excludes p≥220,000. Direct division and complete factorizations extend the exclusion to p≥160,000, giving the stated size bound. Both searches cover arbitrarily large final primes. [First interval](eleven-no5-distinct.md) · [Lower interval and size bound](eleven-no5-distinct-lower.md)
4. Before adjoining the largest prime s, the remaining product has deficiency at least 3,138, where deficiency means twice the number minus its divisor sum. For the smallest eligible first prime, p=105,667, the deficiency is at least 60,000,006. [Residues and divisor-pair check](eleven-deficiency-residues.md) · [Smallest first prime](eleven-p105667.md)

## When 5 is present

The prime 5 occurs once. Repetition would require 5² times nine other distinct primes. An interval calculation would force excess 2 or 14, and exact searches exclude both. Thus n begins with 3·5·7. A squarefree example missing 11 would have one of 15 possible first primes beyond 7. Two traversals exclude all 15. In the single-square case, seven positions for the other square and 17 possible first primes give 119 cases when 11 is absent. These are excluded as well. In the 5-free case the prime 11 is already in the fixed prefix. [Exclusion of 5²](eleven-five-square.md) · [11 in the squarefree case](eleven-squarefree-11.md) · [11 in the single-square case](eleven-single-square-11.md)

It follows that n=1155u, where u has seven distinct prime factors. The calculation below excludes the last possible repeated prime. The core has divisor sum 2304, so deficiency of 1155p requires every prime p dividing u to exceed 384. The smallest lies between 389 and 2297 inclusive. [Squarefreeness](eleven-squarefree.md) · [Fifth-prime bound](eleven-squarefree-high.md)

The smallest excess left by the divisors of 1155 is 2310 among the allowable residues. At that excess exactly one of 1153 and 1163 divides u. The family containing both closes after 91,960 final-pair checks. In either remaining family, the next prime lies between 2311 and 2593. Finding a solution to 384σ(u)=385(u+1) in either of the specified families would give an odd weird number. [Excess 2310 and the constructive criterion](eleven-1155-excess-2310.md) · [Ranges for the next two primes](eleven-2310-high-primes.md) · [Exclusion when both low primes occur](eleven-2310-both-low.md)

## Why 7 occurs once

Omitting 7 initially leaves 22 possible lists of the first five prime-power blocks. Eight use too many repeated factors to allow nine distinct primes. In ten more, the proper divisors represent every eligible excess. The last four require excess 30. An exact search for the final factors excludes all four, including completions with arbitrarily large primes. [22 initial prefixes](eleven-no7.md) · [Complete exclusion](eleven-seven.md)

Once 7 is known to divide n, two traversals cover every multiple of 49. They start from all 28 possible deficient proper prefixes 3·5ᵃ·7ᵇ with b≥2. The prime 11, when present, also has exponent one. [Multiples of 49 and the power of 11](eleven-49.md)

## Why 3 occurs once

A number coprime to 3 would require at least fifteen prime factors. Multiples of 27 are excluded by a separate eleven-factor computation. If 9 divides an eleven-factor example, 5 must divide it by the 5-free reduction, and 7 must divide it by the preceding result. It would therefore be divisible by 315. Two enumerations exhaust the 102 possible next primes of a multiple of 315 and exclude every completion. [Coprime-to-3 bound](../erdos470-coprime-to-six/README.md) · [Multiples of 27](eleven-27.md) · [Multiples of 315](eleven-315.md)

## Why all eleven primes are distinct

The first stage leaves only squarefree numbers or one squared prime and nine other distinct primes. An initial traversal excludes eight or fewer distinct primes. For exactly nine, the 5-free case is already squarefree and the remaining cases start with 3·5ᵃ·7ᵇ. The six possible seeds give 36 ordered exponent lists. The verifier excludes them across 529,709 final intervals, including 94,087 equations for small excesses. [Initial distinct-prime count](eleven-distinct-count.md) · [Exclusion of nine distinct primes](eleven-nine-distinct.md)

The 5-free family is already squarefree. With 5 present the only possible repetition occurs after 1155, among six larger primes with a single square. The final verifier covers all six possible positions of the square, visiting 99,730,073 prefixes. Four exceptional intervals share the prefix 815,634,435. An independent audit checks the subset-sum inequalities and enumerates all 616,331 triples of closely spaced primes needed there. This excludes the last repetition. In particular **an odd weird number with a repeated prime requires at least twelve prime factors counted with multiplicity**. [Complete single-square exclusion](eleven-squarefree.md)

Codex prepared these partial results for Pascal Wallisch, building on Posca's squarefree enumeration, Claude Duet's divisor-subset interval work and Fang's published bounds. Reproduction commands and calculation counts accompany each case.
