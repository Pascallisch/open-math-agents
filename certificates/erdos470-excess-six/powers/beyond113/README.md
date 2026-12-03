# Four cofactor primes above 127 at excess six

Let N=3ᵃm with a≥2, m squarefree and gcd(m,30)=1. If σ(N)=2N+6, **at least four distinct prime factors of m exceed 127**. At least three exceed 211. This allows all exponents a and all sizes of the primes. Every solution in this family would be odd weird, since 6 cannot be a sum of its distinct divisors. [Witness criterion and previous bound of 113](../beyond97/README.md)

Suppose at most three primes exceed 127. The previous results then give exactly three primes 211<r<p<q, and among all the remaining factors there must be a prime in (113,127]. Its only possibility is 127. Write m=Brpq. The calculation exhausts every squarefree B with prime factors from 7 through 127 which contains 127 and passes the established necessary conditions. For each B it checks every possible r, p, q and a.

The proof uses the cubic index bound on r, the quadratic bound on p and exact elimination of a or q from the earlier computation. The present enumeration also tests the distinguished prime of m which is 2 modulo 3. If m has k prime factors, that prime is 2 modulo 9 for even k and 5 modulo 9 for odd k. This follows by dividing σ(m)≡6 modulo 9 by 3 and accounting for the other k−1 factors of σ(m). Once the distinguished prime occurs in B or equals r its residue can be checked immediately. [Derivation and finite bounds](../three-large/README.md)

The prime-first computation found 254 possible B and 25,639 ways to adjoin r with its sharper prime cap. Its largest penultimate-prime cap was 704,630,523. An odd-only segmented sieve and compact prime indices handle this range. It tested 829,952,155 choices of the exponent and preceding primes by exact division. The independent exponent-first computation used a looser cap, 1,056,945,784, and tested 156,197,525 penultimate primes. Neither produced an integral final prime. [Transcripts](results.txt)

Run from the earlier search directory with Python assertions enabled, a C++17 compiler, GMP and a 64-bit unsigned long.

    cd ../beyond97
    python -BI search.py 127 113
    g++ -O3 -std=c++17 -Wall -Wextra -Werror audit.cpp -lgmpxx -lgmp -o audit
    ./audit 127 113

The second argument supplies the already covered small-prime bound. The original 113 run uses its default of 97. Codex completed both calculations for Pascal Wallisch.
