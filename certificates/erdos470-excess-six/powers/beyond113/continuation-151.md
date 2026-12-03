# Four cofactor primes above 151 at excess six

If N=3ᵃm, a≥2, m squarefree and coprime to 30, and σ(N)=2N+6, then **at least four distinct primes dividing m exceed 151, and at least three exceed 211**. Every solution in this family would be odd weird because its only divisors at most six are 1 and 3.

The preceding result gives four cofactor primes above 149 and three above 211. To violate the stronger bound, the three largest cofactor primes r<p<q must all exceed 211, and the largest prime in the squarefree remainder B=m/(rpq) must equal 151. All other primes of B are at most 151. Two computations exhaust this one additional case over all a,r,p,q, using the earlier proved bounds. [Reduction and earlier intervals](continuation.md)

The prime-first computation retained 100 cores B and 24,464 pairs (B,r), with 2,786,323,263 exact exponent tests. The other computation admitted 24,896 such prefixes under its conservative cap, formed 165,894 exponent contexts and tested 114,846,897 penultimate primes. Both had zero integral terminal candidates. [Recorded output](continuation-151-results.txt)

    cd ../beyond97
    g++ -O3 -std=c++17 -Wall -Wextra -Werror audit.cpp -lgmpxx -lgmp -o audit
    python -BI search.py 151 149
    ./audit 151 149

Codex completed the two calculations for Pascal Wallisch.
