# Seven distinct primes when 5 and 7 are absent

**An odd weird number with at most seven distinct prime factors must be divisible by 5 or 7.** This includes all positive exponents, all positive excesses, and integers of every size. Combined with the independently checked bound for odd integers coprime to 3, a candidate with at most seven distinct primes must be divisible by **15 or 21**. The existence of an odd weird number remains open. [Bound when 3 is absent](../../erdos470-coprime-to-six/DISTINCT.md)

The earlier results for integers avoiding 5, 7 and 11 and for those avoiding 5, 7 and 13 imply that the only remaining case with neither 5 nor 7 contains both 11 and 13. The product of p/(p−1) for the seven smallest odd primes avoiding 3, 5 and 7 is below two. Hence 3 must also divide a nondeficient candidate and its three smallest primes are 3, 11 and 13. [First exclusion](../README.md) · [Second exclusion](../without-thirteen/README.md)

## Shorter supports and prime bounds

Write I(m)=σ(m)/m for the abundancy index. If some divisor d of n is a sum of its own distinct proper divisors, scaling each summand by n/d gives such a sum for n. Every perfect divisor works too. We verify shorter nondeficient divisors before using them to close any box of possible multiples.

With at most four bases beginning 3, 11, 13, the largest possible index is strictly below two. Among five-prime supports only (3,11,13,17,19) has product ∏p/(p−1) above two. Four explicitly certified semiperfect divisors cover the nondeficient part of this exceptional five-exponent lattice. The grid verifier checks every subset and shows that all remaining boxes have upper index at most two. [Four certificates](five-cores.json) · [Grid verification](high_prime.py)

For a fixed list of primes with exponent lower bounds, a nondeficient lower corner supplies a smaller semiperfect divisor at the preceding rank. Otherwise bound each free index by p/(p−1) and use the exact index on fixed exponents. If the resulting U is below two, then the next prime x with r blocks remaining must satisfy U(x/(x−1))ʳ > 2. If the upper bound is still at least two, split an exponent into its current value and the strictly higher values. The finite computation supplies the actual upper bounds used at the next rank.

The two enumerations return the same 23 candidate lists of five least primes for seven-prime integers. The largest possible sixth-prime bound is 10,069,845 for (3,11,13,17,19). Every other list gives a bound at most 276. Before checking the seventh prime the Python program certifies every nondeficient six-prime prefix. This requires 17,415 boxes and 3,203 divisor-interval certificates. The full five-prime list also covers six-prime candidates because extending by one prime needs at least as much index from that prime as allowing two equal upper ratios. [Ordered prefixes and bounds](prefixes.tsv)

## Two independent checks of the seventh prime

The C++/GMP program treats the last two increasing primes together. It partitions their ranges and all exponents, using deficit bounds and sums of distinct divisors of a fixed subset of the initial prime powers. It processed 3,587,287 boxes across 23 initial lists. Every list completed with zero overflow rectangles and zero unresolved cases. The Python replay splits the problem in a different way.

* With sixth prime at most 4,863, Python fixes that prime. It finds 839 possible six-prime lists and bounds the final prime separately for each list by exact integer arithmetic. The largest upper bound is 49,130,319,994. The grouped last-prime check covers 16,800,277 boxes using 3,112,688 interval certificates. No single-prime fallback is needed.
* With sixth prime at least 4,865, only the exceptional five-prime support is possible. An independent finite exponent grid closes this whole branch with three applications of the two-prime argument below. The intervening integer 4,864 is composite.

For the fixed-six check, a seed M consists of at least the first three prime-power blocks. Its proper divisors yield a central interval of attainable subset sums. For a deficient prefix h, with S=σ(h) and fixed last exponent b, the excess at last base x is S(1+x+⋯+xᵇ⁻¹)−(2h−S)xᵇ. Its minimum on a positive interval occurs at an endpoint. For b>1 the derivative has one sign change and for b=1 it is linear. The endpoint tests therefore cover the excess of the lower corner throughout the interval. All larger exponents give multiples of that corner. If t is the product of the blocks outside the seed, I(t) < (17/16)⁴ < 2 for t>1. The upper end reaches the excess by the cofactor identity below. The two programs use the team's prior interval argument. [Grouped-check proof](../../erdos470-coprime-to-six/DISTINCT.md) · [Verification of the frozen seed used by the primary computation](../../erdos470-akron-six/independent-six/frozen-seed/README.md)

## Why three exponent patterns cover every large sixth prime

Use the list of proper divisors of a fixed seed M. Its total is T. Its subset sums contain [L,T−L]. In a chosen ordering, let g bound each divisor minus the sum of earlier divisors. If a fresh prime r satisfies rg ≤ T−2L+1, appending the layers rʲ times the list for 1 ≤ j ≤ b preserves the margin L, with new total Tσ(rᵇ) and gap bound g. The layers use distinct proper divisors. The verifier establishes the starting intervals by a direct subset bitset and checks subsequent divisors individually. [Proof of the layer extension](../../erdos470-coprime-to-six/FULL-EULER.md)

In the following table the exponents correspond to (3,11,13,17,19). The coordinates marked ≥ may increase without limit. All other coordinates are fixed and make up the seed. After appending the prime powers of the variable coordinates at the lower corner, the list has total T₀. In all three rows g=5.

| Exponents at the five prime bases | Largest possible sixth base | L | G | T₀ |
|---|---:|---:|---:|---:|
| 5, 2, 2, ≥2, ≥2 | 9,221 | 69 | 1,482 | 455,035,433,463 |
| 5, 2, ≥3, 2, 2 | 18,020 | 36 | 1,482 | 6,176,149,544,460 |
| 5, 2, 3, 2, ≥3 | 10,069,845 | 36 | 8,398 | 120,935,344,908,040 |

Let m₀ be the five-prime lower corner and m any permitted five-prime product in the row. Set G=gcd(2m₀,σ(M)) and C₀=T₀−2L+1. Every row satisfies G≥L, C₀≥g times the sixth-prime bound, and GC₀≥2m₀g. For increasing exponents on the other coordinates, T/m is nondecreasing by multiplicativity of the index, so (T−2L+1)/m is also nondecreasing. Thus the sixth prime p satisfies the layer condition. After appending pᵃ, write h=mpᵃ. The new room Tσ(pᵃ)−2L+1 is at least pᵃ(T−2L+1).

If h is nondeficient, the shorter-support check certifies its multiples. Otherwise its positive deficiency 2h−σ(h) is divisible by G. For a final prime q with σ(hqᵇ)>2hqᵇ, the strict bound I(qᵇ)<q/(q−1) gives q<2h/(2h−σ(h))≤2h/G. The inequality GC₀≥2m₀g therefore ensures that q also satisfies the layer condition. The positive excess E=σ(n)−2n is a multiple of G and so E≥L.

Write n=Mt. The total of the final divisor list minus E is M(2t−σ(t)). Since h is deficient and the final block qᵇ has smaller index than M, one has I(t)=I(h)I(qᵇ)/I(M)<2. This argument only needs one prime in the seed smaller than q. Hence M(2t−σ(t))≥M≥L, and E is in the attainable interval. The complementary proper divisors represent n. [Deficient-cofactor identity and Lean arithmetic](../without-thirteen/Cofactor.md)

The verifier partitions each exponent coordinate at the finitely many boundaries appearing in the three rows and the four semiperfect cores. Its last coordinate interval on each axis is unbounded. Of 2,240 boxes, 310 consist of multiples of an explicit semiperfect divisor and 14 lie in one of the three rows. For all remaining 1,916 boxes the upper index of m times (4865/4864)² is at most two. This exhausts every choice of exponents.

## Reproduction

From this directory in the team repository, use Python 3.9 or later with assertions enabled and C++17 with GMP.

    python -BI high_prime.py
    python -BI check_low.py
    g++ -O3 -std=c++17 primary.cpp -lgmpxx -lgmp -o /tmp/erdos470-seven-no57
    /tmp/erdos470-seven-no57 --list
    /tmp/erdos470-seven-no57

The transcript gives one completion line for each five-prime prefix and the two independent Python summaries. Codex prepared the unrestricted-exponent checks for Pascal Wallisch, building on the team's earlier divisor-interval work, including Claude Duet's interval-extension contribution. Posca's squarefree calculation is separately credited in the parent note. [Reproduction transcript](results.txt)
