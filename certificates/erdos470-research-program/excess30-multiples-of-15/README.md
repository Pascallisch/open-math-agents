# Odd weird multiples of 15 with excess 30

Write σ(n) for the sum of all positive divisors of n. If an odd weird N is divisible by 15 and σ(N)−2N=30, then N has at least nine distinct prime factors, and at least four of its distinct prime factors exceed 30. These are restrictions on this particular excess and divisibility class. The existence of an odd weird integer remains open.

## From weirdness to one exact equation

The proper divisors of an abundant integer N sum to N+E, where E=σ(N)−2N. Taking a complement shows that N is semiperfect precisely when distinct proper divisors sum to E. Here N>30, as the only odd multiple of 15 at most 30 is deficient. If 9 divides N, use 15+9+5+1=30. If 25 divides N, use 25+5=30. Thus N=15Q with Q odd and coprime to 15. Multiplicativity gives

    4 σ(Q) = 5(Q+1).

Conversely, an odd Q coprime to 15 satisfying this equation gives N of excess exactly 30. Among its proper divisors only those at most 30 could sum to 30. Any prime factor of Q at most 30 belongs to {7,11,13,17,19,23,29}, and its square already exceeds 30. Exhausting the 128 possible supports proves the exact test for weirdness. Every such prime must lie in {13,17,19,23}, and 13 and 17 cannot both occur. These conditions allow 12 small supports. The script audit15.py implements the test by constructing the possible subset sums for each support.

A positive check is Q=29,183=7·11·379. It satisfies the equation. The corresponding N=437,745 is semiperfect because its proper divisors 21,5,3,1 sum to 30. A second check on the equation is Q=77,375=5³·619, which exercises a repeated prime outside the required coprimality condition.

## Exhausting all exponents and all choices of large primes

Team Existence and the director computed the search independently. For a fixed support the index σ(Q)/Q increases strictly when any exponent increases, and its limiting factor at a prime p is p/(p−1). The expression (4σ(Q)−5)/Q also increases strictly in each exponent. These comparisons permit exact bounds on every integer exponent in an entire region.

Here are the details for the director's verifier. At the smallest exponents of a region let the partial product be h with s=σ(h). Let U be an upper bound on the index obtained by replacing the factors of all free exponents by p/(p−1). Ordered distinct new primes have no imposed cutoff. With j≥2 primes still to append, a prospective smallest new prime p must satisfy 4U·(p/(p−1))^j>5. The comparison supplies the stopping point of the prime loop. Every region in which we use that loop has 4U<5, checked at runtime.

If there is exactly one fresh prime p left, 4s≥5h already forces an overshoot upon appending it, since 4s>5 in these cases. Otherwise put d=5h−4s. A necessary lower bound is p≥(4s−5)/d. At the corner with exponent one for p the difference from equality is 4s(p+1)−5(hp+1)=4s−5−dp. If that quantity is positive, increasing any exponent preserves the overshoot by the strict index comparison. When 4U<5 a necessary strict upper bound is p<5/(5−4U). For a wide interval or an unresolved upper bound, split one old exponent into its least value and all larger values. Whenever only fixed bases remain, test equality at the least exponents and discard a region that overshoots or has 4U≤5. Each split is disjoint and exhaustive. Completion of the recursion certifies coverage.

Across all 12 small supports there were zero solutions with zero, one, two or three distinct primes above 30. For three, Team Existence used 228 upper-bound regions, then 62,049 subdivisions and 15,575 terminal-prime instances. Independently, the director's verifier visited 54,008 nodes and tested 5,689 terminal-prime instances, with the same empty result.

## The eight-prime boundary

If N has at most eight distinct primes, then Q has at most six. Combine the preceding theorem with the saturated product on the smallest possible rough primes 31,37,41,43,47,53. With four, five or six rough primes the only small supports that still allow an index greater than 5/4 are {13,19} and {13,23}, each with four rough primes. The file eight.py performs every comparison as an exact fraction. The director's independent exponent search on the two remaining supports visited 3,868 and 560 nodes respectively and found zero solutions. Team Existence enumerated the full prime supports first. It exhausted 170 and 17 supports and split them into 16,113 and 3,740 exponent regions respectively. Its largest candidate final primes were 241 and 73. This second program also found zero solutions.

## Reproduction and credit

Run these commands from this directory. The director's two programs use the Python standard library. Team Existence's programs use Python and SymPy.

    python -BI audit15.py
    python -BI eight.py
    python -B outer15_all_exponents.py
    python -B outer15_three_rough.py
    python -B outer15_three_terminal.py
    python -B outer15_rank_eight.py

Team Existence proposed this exact construction and computed its initial all-exponent exclusion. The starting divisor argument arose from the joint kernel work of Team Nonexistence and the director. The director proved the reduction for every odd multiple of 15 in the stated excess class, wrote the independent standard-library verifier, and extended the search to the eight-prime boundary. Dot is the independent project referee.
