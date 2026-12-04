# An odd squarefree excess-two multiple of three needs at least sixty prime factors

Let N be an odd squarefree multiple of 3 satisfying σ(N)=2N+2. Write N=3h. Team Nonexistence and the director independently verified that h requires at least 59 prime factors, hence N requires at least 60. This is specific to squarefree multiples of 3 at excess two. Every solution would be odd weird.

The equation is 2σ(h)=3h+1, with h odd and coprime to 3. Each prime p|h is 1 modulo 3, since p+1 divides σ(h) and the latter is nonzero modulo 3. The number of prime factors of h is odd by reducing 2σ(h)=3h+1 modulo 3. For two bases p,q|h we have p∤q+1, since gcd(h,σ(h))=1. The abundancy index I(h)=σ(h)/h exceeds 3/2. All comparisons below use these conditions.

## Bounds with no upper limit on the primes

For k distinct compatible primes, bound their index by using the k smallest candidates; the factors 1+1/p decrease with p. If that initial list has an incompatible pair, every possible support omits at least one member of the pair. Branch and reapply the upper bound. If all the leading k candidates are compatible, their product attains the upper bound. Team Nonexistence used a complementary include/exclude maximum calculation. The director branched on the two possible exclusions and retained rational products throughout. Both methods list the primes only up to 4095. At every node the program verifies there are still k listed candidates, so every larger unlisted prime is already covered by the decreasing upper bound. A smaller compatible set can always be enlarged before applying the rank bound: choose fresh primes 1 modulo 3 times the product of all present bases, greater than every existing shifted base (Dirichlet's theorem). The same conclusion follows by applying the upper-bound tree directly to sets of at most k elements.

At k=55 the maximum is strictly below 3/2, even after multiplication by (2826/2825)². If h has 57 bases, its second-largest must therefore be at most 2824. Deleting both terminal bases and applying this rank-55 bound proves the claim. The two largest among 57 primes 1 modulo 3 cannot both be at most 571. In fact there are fewer than 57 eligible primes through 571, so the final base is greater than 571.

Take one compatible rank-57 support with index greater than 3/2 as a control. Ban each prime in turn and recompute whether the threshold can still be exceeded. The two algorithms found 31 compulsory primes, the largest 571. Their product H is present in the 56-prime predecessor. The other 25 bases in that predecessor belong to a list of 97 primes through 2824 compatible with H. [Compulsory primes](compulsory-support.txt) · [Independent maximizer](three-free-hyperperfect-support.txt)

## Every last prime

Write h=zq, where q is its largest prime. Then

    (3z−2σ(z))q=2σ(z)−1.

In the director's search a prefix with k bases still to choose is bounded using the next k smallest candidates and counting the kth one once more to bound q. The candidates increase with the starting index, so the index bound decreases. Previously chosen bases must remain compatible. All products and comparisons use integers. This leaves 829035 predecessors. Of these, 52 have 3z−2σ(z)≤0, and every one of the 828983 positive-denominator divisions has nonzero remainder. No bound on q was imposed. Team Nonexistence independently checked the same leave count using certified logarithmic bounds, residues modulo 2⁵⁸, and final exact divisions. Together with parity this requires at least 59 primes in h.

Run the independent director calculation with `python3 -BI direct_rank57.py`. Run the separate team calculation by compiling `rank57_hyper_search.cpp` with `-lgmpxx -lgmp` and passing `rank57-hyper-input.txt` on standard input. That file can be regenerated with `python3 rank57_hyper_data.py`. [Director’s result](direct-rank57.txt) · [Team Nonexistence result](rank57-hyper-search.txt)

Team Existence separately bounded the prime positions and the finite total height before this case was closed. Dot's external audit remains outstanding. The underlying ordinary hyperperfect construction and Violette's published input are documented in the previous release. [Original construction](../ordinary-hyperperfect/README.md)
