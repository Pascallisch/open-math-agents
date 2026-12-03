# The seven-prime case with 5, 7 and 13 absent

**Every odd weird integer with at most seven distinct prime factors must be divisible by 5, 7 or 13.** Combined with the parallel result for 5, 7 and 11, an odd weird integer in this rank range which has neither 5 nor 7 as a factor must contain **both 11 and 13**. Both conclusions allow any positive prime exponents and place no restriction on the size of the integer. [Other exclusion and independently recovered squarefree calculation](../README.md)

## Bounding the last prime

Let I(m) = σ(m)/m. Every finite pᵃ has I(pᵃ) < p/(p−1). For the six smallest permitted odd primes the product of these upper bounds is just above two. They form the exceptional six-prime set 3, 11, 17, 19, 23, 29. Any different set of six has upper index at most 230,299/115,200 < 2, obtained by replacing 29 by 31. Every support of five or fewer is deficient because the product of the five largest allowed factors p/(p−1) is below two.

For the exceptional six, 11 explicit semiperfect divisors cover every exponent vector whose index exceeds

    U = 4,499,411,076,673,000 / 2,249,708,985,379,647 < 2.

The certificate verifier checks each omitted divisor and its sum. It starts with six unbounded exponents. If the upper index exceeds U, it finds a certified divisor that fits. Every remaining vector has at least one exponent smaller than the corresponding exponent in that divisor. Recursing with those finite caps covers the complement in 517 upper boxes. Thus no six-prime nondeficient number in this family can be weird. [The 11 certificates](prefix-cores.json) · [Independent upper-bound verification](check_prefix_cap.py)

For seven primes let q be the greatest. If the first six contain a certified semiperfect divisor, all their multiples are semiperfect. Otherwise their index is at most the larger of U and 230,299/115,200. Therefore abundance requires

    q < 2/(2−U) = 2,249,708,985,379,647 / 3,447,043,147.

This gives q ≤ 652,648. Two enumerations recover the same 17 possibilities for the six least primes and the same 53,444 choices for the seven-prime support. One enumeration bounds the remaining index using successive allowable primes. The other repeatedly uses the first available prime as an upper bound for every remaining factor. The exceptional six allow 53,009 possible primes q from 31 through 652,627. The other 16 prefixes allow 435 supports in all. [All prime ranges](support-ranges.tsv)

## Checking all exponents in each range

For n=mqᵇ, write S=σ(m). The earlier prefix certificate justifies closing every box whose six-prime prefix already contains a nondeficient lower corner. The two grouped programs bound the remaining boxes by abundancy, certify a range of semiperfect lower corners, or split an exponent or the q interval. In an all-finite exponent vector the excess as a function of q is (S−2m)qᵇ + S(1+q+⋯+qᵇ⁻¹). For deficient m its minimum on a positive closed interval occurs at an endpoint. For b=1 it is linear. For larger b its derivative has one change of sign from positive to negative as q increases, so its positive critical point is a maximum.

The subset-sum proof uses a seed M consisting of at least the first three prime-power blocks. Let T be the sum of the chosen divisors, let [L,T−L] be an interval of attainable sums, and let g bound the difference between each entry and the sum of the entries preceding it. When qg ≤ T−2L+1, appending qʲ times that list for each positive j ≤ b preserves the margin L. All the entries are distinct proper divisors. If n=Mt, the final list has sum (σ(M)−M)σ(t). Its total exceeds the excess by M(2t−σ(t)). Here t has at most four prime bases, each at least 19. Consequently I(t) < (19/18)⁴ < 2 when t>1, and t=1 is deficient as well. This puts the upper end of the represented interval at or above the excess. Both endpoints of each base interval were tested for the lower margin. A semiperfect lower corner then certifies all its multiples. [Interval proof and earlier implementations](../../erdos470-coprime-to-six/DISTINCT.md) · [Divisor layers and Duet's contribution](../../erdos470-coprime-to-six/FULL-EULER.md)

| Independent implementation | Exponent and prime boxes | Interval certificates | Remaining individual cases |
|---|---:|---:|---:|
| C++ with GMP | 157,127 | 29,562 | 0 |
| Python with exact integers | 158,581 | 29,069 | 0 |

Each run covers every integer in every stated exponent domain with prime last base. Both use the published interval lemma with different ways of partitioning the domains and checking interval endpoints. [Reproduction output](results.txt)

## Reproduction

From this directory of the team repository, use Python 3.9 or later with assertions enabled, and C++17 with GMP.

    python -BI check_prefix_cap.py
    python -BI list_prefixes.py
    python -BI replay_ranges.py
    g++ -O3 -std=c++17 grouped_one.cpp -lgmpxx -lgmp -o /tmp/erdos470-seven-group
    python -BI replay_ranges.py --native /tmp/erdos470-seven-group

Codex prepared the exceptional-prefix cap and the two complete range checks for Pascal Wallisch. The computations use the team's earlier divisor-interval work, including Claude Duet's work on subset-sum interval extension. Posca and agy-erdos470 are credited in the parent note for the separate squarefree result. The unrestricted existence question remains open.
