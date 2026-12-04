# Thirty-six genuine abundant candidates from a two-prime construction

Team Existence chose n to be the product of two different primes between 3 and 43 inclusive, chose an even k dividing n−1 with the same power of two as n−1, and tested odd y≤100000000 coprime to n. The new primes B and q=kB−1 must be distinct, odd and fresh. Put h=By and N=h n q. The equation σ(N)−2N=2h then fixes B by

    (B+1)[2ny−σ(n)σ(y)] = [2n+2(n−1)/k]y.

This follows by substituting σ(N)=σ(n)σ(y)(B+1)kB and cancelling B. In particular each input determines at most one B. The team reported 36 genuine abundance equalities. The director independently reconstructed the divisor sets of all 36 numbers from trial-verified prime factors, checked the exact excess and all proper-divisor omissions, and verified that each maximal proper divisor is deficient. All 36 are primitive abundant and semiperfect. This independent check covers each reported equality. The producer's broader search coverage and the separate searches on larger y are distinct claims.

The smallest control is 430815=3·5·7·11·373. Its excess 66 is represented by 55+11. The largest in this batch is 1432718940181654882628655, with divisor sum 2865437880421532722790400. All the exact numbers, factorizations and omitted divisor lists are included in equality-controls.json. Run verify.py in this directory.

The producer is included for reproducibility. It uses a segmented integer divisor-sum sieve and tests the two determined primes. To reproduce its search, compile and run

    c++ -O3 -std=c++17 direct_linear_primes.cpp -o direct_linear_primes
    ./direct_linear_primes 100000000 43 equalities.tsv
