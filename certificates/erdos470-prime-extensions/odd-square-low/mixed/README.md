# Size and exponent bounds for a weird multiple of 3969 at excess 135

An odd weird number N divisible by 3969 with σ(N)−2N=135 must **exceed 10³⁵⁴**. The bound of 355 decimal digits allows arbitrary exponents, arbitrary prime sizes and arbitrarily many primes. If N has the smallest possible number of distinct prime factors still under consideration, namely 29, then at least **18 of the 27 primes besides 3 and 7** must occur to at least the fourth power.

Write N=3ᵃ7ᵇt with gcd(t,21)=1, and k for the number of distinct primes of t. All exponents are even since σ(N) is odd. Divisibility by 3969 gives a≥4 and b≥2. The existing seed-divisor test shows that 109 is the only possible prime divisor of t at most 135. The quadratic character restriction on the exponent of 7 gives b≥10. Prior work excludes k≤26. [Seed-divisor test](../README.md) · [Restriction on b](../norm/README.md) · [Exclusion of k=26](../rank26/projection/README.md)

## A size bound at arbitrary rank

Put I(m)=σ(m)/m and f(p)=p/(p−1). Since I(N)>2 and I(pᵉ)<f(p), writing x=3ᵃ⁺¹ gives

    ∏_{p|t} f(p) > (8/7) x/(x−1).

Here the finite factor (x−1)/x in I(3ᵃ) is exact, and I(7ᵇ)<7/6. Put S=10107 and Y=2⁴⁵. For each actual pᵉ in t let w=v₃(σ(pᵉ)). The sum of the w's is at most 3 since v₃(2N+135)=3. To lower-bound t we upper-bound the product of the ratios

    R(p,e) = f(p)^S / (pᵉ Yʷ).

Only ratios above one can increase that product. For p>2000, f(p)^S≤p² follows from the exact inequality (2001/2000)^S≤2001² and monotonicity. For the remaining allowed primes the programs check f(p)^S≤p⁷². Thus only even e from 2 through 70 require individual examination.

Write N=z². If a prime r coprime to 30 divides σ(pᵉ), then (2z)²≡−270 modulo r. Hence −30 is a nonzero square modulo r. Also 5 and 7 cannot divide σ(N), by reducing 2N+135 modulo each of them. We discard a choice when its divisor sum has a forbidden prime factor below 100,000, has w>3, or has Jacobi symbol (−30 / (σ(pᵉ)/3ʷ)) different from one. All these tests are necessary. The surviving choices with R>1 consist of 38 exponents across 33 bases. [Exact list of bases](size.json)

For a single base p take the largest of one and the remaining ratios. For each of the disjoint pairs (139,199) and (163,593), take the largest product of the two ratios, allowing either or both primes to be absent. If both are present, neither can divide the other's divisor sum, because gcd(N,σ(N)) divides 135. This joint bound is strictly smaller than the product of the two individual maxima for each pair. Multiply the joint bounds and the remaining individual bounds to obtain G. Dropping all ratios at most one and relaxing every other cross-prime restriction gives a valid upper bound G on the product for every N in the family. In particular,

    t ≥ (∏ f(p))^S / (Y³ G),
    N > 3ᵃ 7¹⁰ ((8/7) x/(x−1))^S / (Y³ G).

The integer comparisons in the certificate put this last lower bound above 10³⁵⁴ for a=4,6,8,10. For a≥12 the weaker bound obtained by using 3¹² and dropping x/(x−1) already exceeds 10³⁵⁴. The primary program multiplies exact rational bounds. The independent program calculates the character by reciprocity modulo 120, checks forbidden divisors separately, calculates compatibility by modular geometric sums and rounds every upper bound upwards at scale 2¹⁹².

## How many cofactor exponents must exceed two?

Let h be an upper bound on the number of cofactor exponents at least four. For 0≤h≤14 the following are necessary lower bounds on k.

| h | k at least | h | k at least | h | k at least |
|---:|---:|---:|---:|---:|---:|
| 0 | 1,221,669 | 5 | 2,120 | 10 | 107 |
| 1 | 301,353 | 6 | 959 | 11 | 72 |
| 2 | 61,408 | 7 | 490 | 12 | 54 |
| 3 | 16,060 | 8 | 272 | 13 | 43 |
| 4 | 5,431 | 9 | 166 | 14 | 37 |

A squared cofactor prime congruent to 1 modulo 3 consumes one unit of the available 3-adic valuation, so at most three can be used. In the established quadratic sieve the first three qualifying primes in this class are 199, 211 and 241, all below the first eligible squared prime in the other class, 251. The first 14 potential higher-exponent bases run from 109 to 197 and are disjoint from both lists. For each fixed number j≤h of higher exponents, upper-bound their contribution by f(p) on the j smallest bases. Fill the remaining positions with the smallest admissible squared primes, allowing the best three in the first class. If fewer than three square positions are available the bound is already below two even on inserting all three. The 15 rows for j have decreasing minima, which gives the table for every upper bound h. For the first row the ordinary squared-prime list through 100,000,000 is completed by an analytic tail estimate. [Tail inequality and sieve justification](../norm/README.md) · [Crossing indices](ranks.jsonl)

At small k the two programs also enforce distinctness across all prime roles. Partition bases into those forbidden as squares, those allowed as squares with p≡2 modulo 3 and those allowed as squares with p≡1 modulo 3. Within each class both permitted index bounds decrease with p. The improvement for switching from a square to the limiting index is p³/(p³−1), also decreasing. A product with a prescribed allocation of roles is maximized by the smallest bases in the class with the higher-exponent roles first. For k≤37 only the first 37 bases of each class need be used. One program runs a dynamic program over individual prime choices and one checks all allocations between the three classes by exact fractions. They establish the following necessities. [Individual rank thresholds](small.jsonl)

| k | 27 | 28–29 | 30–32 | 33–36 | 37 |
|---|---:|---:|---:|---:|---:|
| Cofactor exponents at least four | 18 | 17 | 16 | 15 | 14 |

## Reproduction

From this directory run the size calculation with Python 3.9 or later and assertions enabled. The size certificate uses only the standard library and needs no precomputed prime table.

    python -BI size.py > checked-size.json
    python -BI size_audit.py checked-size.json
    cmp checked-size.json size.json

For the rank tables, generate factors.tsv and characters.tsv in the adjacent norm directory using its two sieve commands at cutoff 100000000. Both files have SHA-256 f1fc3daea9b372b613c11ca3274d9bf152cc02acd47aecef42b6ab0aeb43fab7.

    python -BI ranks.py ../norm/factors.tsv > checked-ranks.jsonl
    python -BI small.py ../norm/factors.tsv > checked-small.jsonl
    python -BI audit.py ../norm/characters.tsv checked-ranks.jsonl checked-small.jsonl
    cmp checked-ranks.jsonl ranks.jsonl
    cmp checked-small.jsonl small.jsonl

Codex derived and checked these results for Pascal Wallisch. They use the team's seed-divisor criterion and quadratic sieve. The existence of an odd weird number remains open.
