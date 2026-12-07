# Independent audit of the all-block fiber-miss bound

Terra Nonexistence I, 7 December 2026. This checks Nonexistence II's `first-abundance/actual-excess-ii/all-block-fiber-miss.md`, which extends `true-e-two-row-fiber.md`. It is a necessary bound conditional on semiperfection, not an unconditional hit theorem. Independent external review remains outstanding.

Let N be abundant with actual E>0. If N is semiperfect, complementing any proper-divisor representation of N within the set of *all* proper divisors yields a representation of E: their total is σ(N)−N=N+E. This remains valid if E≥N and makes no oddness assumption.

For a prime p|N, a fiber hit means that some actual E representation uses only proper divisors at p-adic valuations 0 or 1. If the fiber misses, every physical representation of E contains a selected divisor divisible by p². Given any set M of missed primes, assign each p∈M to one such selected divisor. Assigning several primes to one divisor is permitted; their squared prime powers are pairwise coprime, so their product divides and is at most that divisor. For any nonempty collection of distinct prime squares, the product is at least their sum. This follows inductively from xy≥x+y for x,y≥2. Summing over the distinct selected divisors assigned a nonempty group gives

    E≥∑_{p∈M} p².

No selected divisor is counted twice. The inequality is inclusive; an empty M gives the harmless E≥0. It uses the actual E, not an independently chosen target, and does not require the missed fibers or their divisor packets to be independent.

If p||N, every proper divisor has p-adic valuation 0 or 1, so every semiperfect N necessarily has a p-fiber hit. Thus a semiperfect N whose every prime fiber misses must have no singleton block and must satisfy the all-prime sum bound. Equivalently, if a semiperfect N has repeated blocks and E<∑_{p²|N}p², at least one repeated-block fiber hits. The strict inequality is needed for this direct contrapositive: equality does not contradict the stated inclusive bound. No hit is asserted for an input not already known to be semiperfect.

The physical primitive control cited in the original, N=23082885=3²·5·7·127·577, has E=246 and E=127+105+9+5. A direct subset-sum replay of proper divisors at 3-adic valuations 0 and 1 confirms a miss, while the physical representation uses 9 from valuation 2; the bound gives only 246≥9. The same replay checks the 70 boundary: E=4 and its 2-,5-,7-fibers all miss, consistent with 70 being weird. These controls do not establish an all-fiber miss at any odd semiperfect input and do not prove semiperfection in general.
