# Four forced primes in the nine-prime cofactor

Let n=3ᵃm be odd with a≥2, m squarefree, gcd(m,15)=1 and σ(n)=2n+6. If m has nine prime factors, the four smallest must be **7, 19, 23 and 31**. The elementary two-prime reduction is in the parent directory. It shows that the first prime is 7 and the second is 19 or 23. Exactly one cofactor prime is 5 modulo 9, and all others are 1 modulo 6.

Write X=3ᵃ. The identity X(3σ(m)−4m)=σ(m)+12 requires σ(m)/m>4/3, and gcd(m,σ(m))=1. A proper prefix m′ also satisfies σ(Xm′)<2Xm′. Indeed the identity E(n)=pE(n/p)+σ(n/pᵇ), with pᵇ exactly dividing n, makes every one-prime deletion deficient because the complementary divisor sum exceeds 6. Deficiency passes to divisors.

## Small upper bounds for the largest prime

Suppose the first eight cofactor primes have abundancy at most S/M<4/3. For their ninth prime P, the full cofactor must cross 4/3, giving P<3S/(4M−3S). In the table S/M is the product of (p+1)/p over the displayed eight primes. Each listed product bounds every possible prefix in the corresponding case.

| Fixed cofactor prefix | Primes omitted | Eight primes yielding the upper bound | Largest possible P | Compatible nine-prime sets | Sets above 4/3 |
| --- | --- | --- | ---: | ---: | ---: |
| 7, 23 | 31 | 7, 23, 37, 43, 61, 67, 79, 103 | 115 | 2 | 1 |
| 7, 23, 31 | 37 | 7, 23, 31, 43, 67, 73, 79, 103 | 161 | 49 | 4 |
| 7, 23, 31, 37 | 43 | 7, 23, 31, 37, 67, 79, 103, 109 | 142 | 1 | 1 |
| 7, 19 | 23 and 31 | 7, 19, 43, 59, 61, 67, 73, 79 | 171 | 420 | 5 |

In each of the first three rows, 23 is the sole exceptional prime. All remaining primes equal 1 modulo 6. A factor 7 rules out 97, a factor 31 rules out 61, and a factor 37 rules out 73 by coprimality with the divisor sum. In the first row, the pair 37,73 cannot occur together. If 73 occurs without 37, replace it with 37 when taking the upper bound. The six smallest entries of that relaxed list are 37,43,61,67,79,103. Selecting the smallest remaining eligible primes gives the second and third rows. In the fourth row, 37 is ruled out by 19, and the exceptional prime must be 5 modulo 9. The first six permissible primes beyond 19 with 23 and 31 omitted are 43,59,61,67,73,79.

For each row, the verifier enumerates all cofactor sets to the stated bound and checks X=(σ(m)+12)/(3σ(m)−4m) by integer division. None gives a power of 3 with X≥9.

## Closing the second-prime 23 case

The first three rows leave the prefix (7,23,31,37,43), with four more primes. There is a uniform bound on a. Before a partial cofactor has crossed 4/3, write its product as M, its divisor sum as S, the number of remaining primes as r and their smallest as p. The full cofactor crosses 4/3, so

    3S/(4M) > (p/(p+1))ʳ ≥ 1−r/(p+1).

As 4M−3S is a positive integer, p<4rM. Starting with U=7·23·31·37·43 and replacing U by 4rU² for r=4,3,2,1 bounds the product at its first crossing. Equality 3S=4M is impossible because 3 does not divide M. If the first crossing is proper, deficiency of XM gives X<S/(3S−4M)≤S. If it is the full cofactor, X≤S+12. Both bounds are at most 2⁹U+12<3²⁷².

For 2≤a≤271, the direct verifier screens 205 exponents and 3,178 three-term choices (a,p,q) for the first two of the final four primes. For each choice let A be the divisor sum of the fixed prefix divided by 6 and B its product divided by 3, with p and q included. The last two primes r<s must satisfy B rs+1=A(r+1)(s+1). Putting d=B−A and K=AB−d gives 0<dr−A<√K. The verifier tests all 49,357 remaining integers r that equal 1 modulo 6, then obtains s by exact division. There are zero ordered integral solutions.

## Independent traversal and the second-prime 19 case

The paired verifier also replays the entire (7,23) branch directly. For (7,19), ordering, coprimality, the mod-9 condition and the abundancy upper bound give possible third primes 23,31,43,59,61,67. Both traversals exclude every alternative to 23. After (7,19,23), the same tests yield fourth primes 31,43,61,67,73,79. Both traversals close every alternative to 31.

The first traversal branches before the first 4/3 crossing with X free. Once a proper prefix crosses, deficiency bounds X and it continues at fixed exponents. The separate traversal bounds X across the full subtree first. At fixed X it constructs a distinct list of smaller allowable primes for its upper estimates, prunes with an interval for their product, and verifies terminal completions by integer division or a product discriminant. The transcript records the separate exponent cap, node counts and terminal tests at each prefix.

Run these commands from this directory with Python 3.9 or later and assertions enabled. The paired replay uses the existing search.py and audit.py in the parent certificate directory.

    python -B -I bounds.py
    python -B -I finish23.py
    python -B -I paired.py

Codex prepared the repeated-3 calculation for Pascal Wallisch. The resulting five-prime tail is exhausted in the [complete nine-prime certificate](COMPLETE.md).
