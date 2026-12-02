# A lower bound for every repeated-three squarefree cofactor

**If σ(n)=2n+6 for n=3ᵃm, with a≥2, m squarefree and gcd(m,15)=1, then n>10³⁰.** This bound applies to every number of prime factors in m and every position of its exceptional prime. An n satisfying these hypotheses would be an odd weird number.

The existing certificates exclude up to nine cofactor primes with no magnitude bound. The cases through seven, the eighth, and the ninth are documented in the [base certificate](../README.md), [eight-prime certificate](../EIGHT.md), and [nine-prime certificate](../NINE.md). For n≤10³⁰ there can be at most nineteen cofactor primes. Already nine times the product of the twenty smallest primes at least 7 is 80,119,354,706,782,755,406,687,205,397,837. For each remaining number k of cofactor primes, both searches bound a by multiplying 3ᵃ by the product of the k smallest primes at least 7.

## Necessary conditions

The sum of the proper divisors of n is n+6. A subset summing to n would leave a complementary subset summing to 6. The only divisors at most 6 are 1 and 3. Hence n is weird. Every proper divisor of n is deficient. A perfect divisor would make n semiperfect by scaling its proper divisors. A square divisor is a power of 3 and is deficient. An abundant nonsquare divisor d has even σ(d), hence σ(d)≥2d+2. Writing n=ud with u≥3 odd, the scaled divisors of d and the additional divisor 1 would give σ(n)>uσ(d)≥2n+6.

Since n is divisible by 9, σ(n)≡6 modulo 9, so σ(m) contains exactly one factor of 3. Exactly one prime q in m is 2 modulo 3. It is 2 modulo 9 for even k and 5 modulo 9 for odd k. All other cofactor primes are 1 modulo 6.

At a fixed proper prefix let N be its value, S its divisor sum, r the number of primes still missing, and T their product. The target equation requires

    2N T+6 = S∏(pᵢ+1),     N T≤10³⁰.

When the exceptional prime has already appeared, T≡1 modulo 6. Otherwise T≡5 modulo 6. Also 2N T≡−6 modulo 2ʳS. The two congruences give a single product progression or are incompatible.

To bound this progression, the verifiers find componentwise lower bounds on the ordered primes. If Q and R are the products of the first r−1 lower bounds and of their successors, and 2NQ>SR, then

    T ≤ Q(SR−6)/(2NQ−SR).

This follows from the two-variable derivative argument in [the product bounds](WITH-SEVEN-PRODUCTS.md), with 6 as the excess. The additional unconditional bound T>(rS/(2N−S))ʳ follows by expanding the divisor sum and applying AM–GM. At a node whose progression is too long, the searches continue with its next admissible prime. The prime table bounds are checked on any branch that still needs expansion.

## Two complete searches

The ordinary-product search starts before any cofactor prime has been fixed. It covers all ten possibilities k=10,…,19, including both parities of k. It checked 198,475 candidate products in 1,723,925 visited prefixes. Every candidate factorization was checked for primality and exact product. Of those, 1,165 candidate tuples passed the required prime count and residue checks. None satisfied the divisor-sum equation.

The independent search instead writes V=∏((pᵢ+1)/2). If c is the necessary residue of T modulo 6, it solves the linear congruence

    2ʳ S V ≡ 2Nc+6 modulo 12N.

It factors each candidate V and enumerates divisors x of V for which 2x−1 is a prime divisor of T. Dividing both products and recurring recovers every compatible increasing prime tuple. For k=10,…,19 this traversal uses the divisor-sum gcd tests without preselecting which of the possible exceptional residues modulo 9 occurs. It visited 2,314,114 prefixes and tested 406,083 shifted products, with zero completions. At k=10 the [proved prefix reductions](WITH-SEVEN-FORCED-11.md) permit a separate replay using the companion shifted-product verifier. That computation revisited all three initial prefixes 7,11,19 and 7,11,31 and 7,19,29,31. The last branch is also independently excluded without a size bound. It visited 1,160,315 nodes and tested 199,942 shifted products, with zero completions.

Run from this directory with python-flint and assertions enabled. The synthetic positive controls include known prime solutions at the specified magnitude and verify their removal when the bound is lowered by one.

    python -B with_seven_family_products.py 30 10
    python -B with_seven_family_shifted.py 30 10
    python -B with_seven_shifted.py magnitude 30

The complete transcripts appear in with_seven_family_products.txt, with_seven_family_shifted.txt and with_seven_shifted_ten.txt. Codex prepared this calculation for Pascal Wallisch.
