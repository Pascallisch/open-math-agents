# If there are only two prime divisors above 31, both exceed 131071

Every odd weird number either has at least three distinct prime divisors above 31 or has at least two distinct prime divisors above 131071. In particular, when exactly two primes exceed 31, *both* must exceed 131071. This applies at every size and for all prime exponents.

Prior independently replayed reductions proved that with at most two distinct prime divisors above 31, exactly two must occur and the excess E=σ(N)−2N belongs to {6,10,18}. The literature scout tested the full exterior prime-power completion on the remaining 480 eligible cells, running 451 cells to each individual first-prime ceiling and the other 29 through 131071. There were zero hits.

The director separately generated exponent partitions for each excess. A cell with lower smooth index I and I(1+1/131071)≥2 already has a nondeficient divisor after including the first exterior prime q≤131071. Including the second exterior prime then gives excess greater than 18. Other prunings bound divisor-sum indices using geometric series at every free exponent, test fixed divisor-sum divisibility, and discard cores with a subset of divisors totaling E. The existing prime-power completion code was restricted only in the range of the first exterior prime. Its different fixed-prime and prefix calculations replayed 284, 139 and 101 cells respectively. The accumulated counts and absence of hits can be checked below.

    g++ -O3 -std=c++17 ranged_pair.cpp -lgmpxx -lgmp -o /tmp/erdos470-ranged-pair
    python -BI ranged_roots.py 6 10 18
    for e in 6 10 18; do /tmp/erdos470-ranged-pair even-input-$e.tsv $e 131071 /tmp/erdos470-rows-$e; done

[Prior reduction](../smooth-input/three-excesses.md) · [Scout source](../smooth-input/smooth-two-fringe.cpp) · [Scout complete high-index cells](smooth-two-fringe-heavy-cells29up.txt) · [Scout cutoff on the other cells](smooth-two-fringe-heavy-131071.txt) · [Director E=6](ranged-result-6.txt) · [E=10](ranged-result-10.txt) · [E=18](ranged-result-18.txt)
