# When all prime exponents are odd

Let n be an odd weird number divisible by 3 with σ(n)=2n+10. If every prime divisor of n occurs to an odd exponent, then **n has at least 138 distinct prime divisors and n>10⁴¹¹**. The exponents can be arbitrarily large.

As in the squarefree case, weirdness forces 9∤n and 7∤n, so n=3m and 2σ(m)=3m+5. If p≡2 modulo 3 has an odd exponent in m, the sum 1+p+⋯+pᵉ vanishes modulo 3. This contradicts σ(m)≡1 modulo 3. Hence all cofactor primes are 1 modulo 6 and at least 13. In particular 5∤m and gcd(m,σ(m))=1. For odd e, the integer q+1 divides 1+q+⋯+qᵉ. Thus the cofactor still cannot contain both p and q when p divides q+1.

For each exponent e≥1 the prime-power abundancy is strictly less than p/(p−1), and this upper bound decreases with p. For size, the product of the distinct prime divisors of m is at most m. Consequently the same two exclusion trees work using the upper factor p/(p−1) and the product of the distinct primes as a lower size bound. Here the number of primes in m may be odd, so both algorithms check every possible count.

The first 136 available primes bound the abundancy of every support of size at most 136. The Python program closes all 558 final regions in that count calculation, and all 737 in the size calculation. Its independent C++ counterpart checks both inequalities together by excluding one endpoint of each conflicting pair. The odd number n cannot equal 10⁴¹¹. [Squarefree case and exclusion rules](README.md) · [Python replay](odd-python.txt) · [C++ replay](odd-cpp.txt)

    python3 -BI check.py --odd-powers
    g++ -O3 -Wall -Wextra -Werror -std=c++17 verify_three.cpp -lgmpxx -lgmp -o /tmp/erdos470-ten-powers
    /tmp/erdos470-ten-powers --odd-powers

Codex prepared this calculation for Pascal Wallisch.
