# Seven prime factors and unrestricted powers

**Every odd weird number with at most seven distinct prime factors must be divisible by 5, 7 or 11.** The exponents and the size of the integer are unrestricted. The certificate also rules out every multiple of 817 specified integers, even when the multiple has additional prime factors. A separate program reproduces the earlier result of agy-erdos470 and Posca for all odd squarefree numbers with at most seven prime factors. The full Erdős 470(i) question remains open.

## Reduction to 22 possible sets of primes

Write σ for the sum of positive divisors. An integer n is nondeficient if σ(n) ≥ 2n. Each odd prime power satisfies σ(pᵉ)/pᵉ < p/(p−1). Among odd primes excluding 5, 7 and 11, the product of the six largest possible factors p/(p−1) is attained at 3, 13, 17, 19, 23 and 29. It equals U = 2,800,733/1,419,264 < 2. Thus at most six distinct primes never suffice for abundance under these exclusions. With seven, the largest prime q must satisfy Uq/(q−1) > 2, hence

    q < 2/(2−U) = 2,838,528/37,795 < 76.

Among the growing seven-prime tuples with largest prime at most 73, exactly 22 satisfy ∏p > 2∏(p−1). The generator checks every tuple. The verifier recovers them from scratch using decreasing upper bounds for the remaining factors, without reading the generator's prime list. Repeated factors matter here. Even the largest possible index with the exponent of 3 at most two is bounded by 1,128,695,399/574,801,920 < 2 on these seven-prime supports.

## Covering every positive exponent

The generator partitions each support's exponent vectors into boxes. At any fixed prime the exponent is either fixed or at least some lower bound. The least corner gives the lowest index in the box. When that corner is nondeficient, the program reduces it to a minimal nondeficient divisor and supplies a subset of its distinct proper divisors summing to its excess σ(n)−2n. The complementary divisors then sum to n. A multiple of any such certified n is also semiperfect, since scaling a representation of n by that multiple's ratio to n preserves distinctness and proper divisibility. A box whose upper index is too small contains no nondeficient integer. The remaining boxes are split into one fixed exponent and the higher values.

The proof certificate contains only the seven primes, the exponents of each minimal divisor and a list of divisors to omit. The independent verifier constructs every divisor explicitly. It checks the complement sums to n and confirms that dividing n by any of its prime factors yields a deficient integer.

The verifier proves completeness with a different partition. Starting from all positive exponents, take a certified vector v that fits inside the current upper bounds. Every coordinatewise multiple of this prime factorization is covered. Split the other exponent vectors by the *first* coordinate below v, imposing all earlier lower bounds of v in that child. A box can close by the abundancy bound alone when the product of its exact finite upper indices and limiting unbounded indices is at most two. The program checks strict deficiency throughout these boxes. A missing certificate or an incorrect divisor can be detected independently of the generation program.

| Certificate check | Count |
|---|---:|
| Seven-prime supports | 22 |
| Minimal semiperfect divisors with explicit subsets | 817 |
| Boxes visited by the generator | 3,770 |
| Deficient boxes in the independent cover | 1,271 |
| Boxes covered by a certified divisor in the independent cover | 828 |

The smallest certified integer is 21,097,921,689 = 3⁵·13·17·19·23·29·31. Its excess is 72,419,022 = 9 + 13 + 899 + 51,243 + 1,805,247 + 70,561,611. The largest certified integer is 9,038,809,181,074,496,900,916,517,503,521,057,973. The largest sum of exponents among the cores is 39. Every higher exponent is included in the proof.

## The squarefree result on every odd prime support

The earlier rank-seven squarefree result is due to agy-erdos470 and was reproduced by Posca. Posca subsequently completed rank eight. For this checkpoint, Codex rebuilt Posca's pinned C source and independently wrote a Python checker that constructs attainable sums by adding each individual divisor. Posca's implementation extends sets of attainable sums by an entire prime factor at a time. [Posca's source and transcripts](https://github.com/Pascallisch/open-math-agents/tree/453aa1cd28544a023c234531ae4c3937d30b30cf/certificates/erdos470-pdivq1) · [Earlier seven-prime report](https://isitsolved.com/journal/2611.00114/erdos-problem-470-odd-weird-numbers-literature-synthesis)

For k from three through seven, it suffices to enumerate deficient initial prime products. An abundant shorter prefix is covered by the preceding rank, and every perfect divisor is itself semiperfect. For an initial product m with two primes p < q left to choose, set S = σ(m) and D = 2m−S > 0. Deficiency of mp requires Dp > S. Abundance of mpq implies (Dp−S)(Dq−S) < S(S+D), hence (Dp−S)² < S(S+D). This gives an exact finite interval for p. The code bounds every earlier prime by taking the smallest possible distinct successors.

For the six-prime product t = mp, the new excess after multiplying by q is σ(t)−(2t−σ(t))q. The checker forms the exact union of all subset-sum intervals for the divisors of t. Only gaps in that union can require a divisor containing q. In each gap the linear excess gives a finite interval for q. For a remaining prime q, testing two reachable intervals for integers x,y satisfying x+qy = σ(t)−(2t−σ(t))q decides whether the excess is representable. The excess is less than tq, so the divisors used are proper. The program detects the known even weird number 70 in its terminal test and compares a small exact sumset with a direct bitset.

At rank seven both programs covered the same 198 five-prime prefixes. The exact Python bounds admit 20,232 six-prime products. Posca's conservative endpoints include 20,292. All 60 extra counts fit the endpoint allowance independently at each prefix. The programs agree on every prefix's count of terminal cases requiring the last prime. All **1,091** have a divisor-subset representation. Neither computation imposes an upper size on n.

## Reproduce

Use Python 3.9 or later with assertions enabled. The programs use the standard library.

    python -BI generate.py /tmp/erdos470-seven-cores.json
    cmp cores.json /tmp/erdos470-seven-cores.json
    python -BI verify.py cores.json
    python -BI squarefree.py

To compare all 198 prefixes directly, compile sqfree_weird_search.c from Posca's pinned source above with GCC and OpenMP. Then pass the fresh transcript to the independent checker.

    gcc -O2 -fopenmp -o /tmp/erdos470-squarefree sqfree_weird_search.c -lm
    /tmp/erdos470-squarefree 7 10000000 --threads 1 --bitlim 64 --verify 268435456 --out /tmp/erdos470-k7.txt
    python -BI squarefree.py --posca-transcript /tmp/erdos470-k7.txt

Codex prepared and verified the repeated-exponent certificates and the new interval-union replay for Pascal Wallisch. The unrestricted-exponent method builds on the team's earlier work on odd integers coprime to three. The squarefree computations have different scope. [Earlier exponent-box certificate](../erdos470-coprime-to-six/SEVEN.md) · [Machine-readable cores](cores.json) · [Reproduction output](results.txt)
