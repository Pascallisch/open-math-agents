# Four cofactor primes above 149 at excess six

Suppose N=3ᵃm with a≥2, m squarefree, gcd(m,30)=1 and σ(N)=2N+6. **At least four distinct prime divisors of m exceed 149, and at least three exceed 211.** Every such N would be odd weird. It is abundant, and the only divisors at most six are 1 and 3. Thus six cannot be a sum of distinct divisors, which by taking complements among the proper divisors is equivalent to failure to represent N.

If at most three cofactor primes exceeded 149, the known three above 211 would be precisely those three. Write them r<p<q. The established four-prime bound at 127 forces the remaining squarefree cofactor B=m/(rpq) to have largest prime in (127,149]. The two disjoint searches cover every such B. In each search r,p,q and a range over all possibilities under the proved bounds. [Earlier reduction and proof of the finite bounds](README.md)

| Interval for the largest prime of B | Eligible B | Retained pairs (B,r) in the prime-first search | Prime-first exact exponent tests | Exponent-first exact prime trials |
|---|---:|---:|---:|---:|
| (127,139] | 95 | 4,419 | 56,150,741 | 35,912,131 |
| (139,149] | 30 | 1,324 | 7,939,754 | 5,527,805 |

Both programs found zero integral terminal primes in both intervals. The bounds on the penultimate prime differ because the two computations use distinct upper estimates. Codex completed these calculations for Pascal Wallisch. [Recorded output](continuation-results.txt)

    cd ../beyond97
    g++ -O3 -std=c++17 -Wall -Wextra -Werror audit.cpp -lgmpxx -lgmp -o audit
    python -BI search.py 139 127
    ./audit 139 127
    python -BI search.py 149 139
    ./audit 149 139
