# A squarefree odd weird multiple of 3 at excess ten exceeds 10⁵⁷²

If n is odd, squarefree, divisible by 3 and weird, and σ(n)=2n+10, then **n has at least 183 distinct prime divisors and n>10⁵⁷²**. The argument permits arbitrarily large primes. Allowing arbitrary odd exponents still forces at least 138 distinct prime factors and n>10⁴¹¹. [Odd-exponent extension](ODD-EXPONENTS.md)

## The restriction on the cofactor

For an odd abundant number of excess ten the proper divisors sum to n+10. A subset represents n exactly when its complement represents 10. The only partitions of 10 into distinct positive odd integers are 1+9 and 3+7. Consequently an odd solution of σ(n)=2n+10 is weird precisely when 9 and 21 both fail to divide n.

Write n=3m. Squarefreeness gives 3∤m, and weirdness gives 7∤m. Multiplicativity yields 2σ(m)=3m+5. Thus σ(m)≡1 modulo 3. A prime p≡2 modulo 3 dividing the squarefree m would contribute a factor p+1 divisible by 3 to σ(m). Every cofactor prime is therefore 1 modulo 6 and at least 13. If k is the number of these primes, then σ(m)≡(−1)ᵏ modulo 3, so k is even. In particular 5∤m. Any common divisor of m and σ(m) divides 5 by the displayed equation, hence gcd(m,σ(m))=1. The support cannot contain both p and q when p divides q+1.

It remains to use the necessary strict inequality σ(m)/m>3/2. For any family of allowed primes, the k smallest ones simultaneously minimize their product and maximize the product of (p+1)/p. This supplies exact rational bounds across an infinite family, including primes beyond the verifier's table.

## Two exact calculations

For the factor count, take the 180 smallest available primes. Their abundancy is an upper bound for the abundancy of any support of at most 180 allowed primes. Close the branch if this bound is at most 3/2. Otherwise find a conflicting pair in this list. Every compatible support either omits the first prime of the pair or omits every neighbor of that prime. The Python verifier follows both branches. It closes all 1,766 final regions. Since k is even, k≥182 and n has at least 183 distinct prime divisors.

For the size check, multiply the smallest available primes in increasing order, maintaining their exact product M and divisor sum S. Stop at the first even count for which 2S>3M, or when 3M≥10⁵⁷². In the second case, an earlier even count had insufficient abundancy and any later count gives at least this product. In the first case, every compatible support with sufficient abundancy has at least this many primes. If the size cutoff has not yet been attained, split a conflicting pair as above. All 2,441 final regions close. The odd integer n cannot equal 10⁵⁷².

The independent C++ verifier generates primes with a different sieve, tests the count and size bounds together, and branches by excluding each endpoint of a conflicting pair separately. Both programs enforce that the table contains all the small primes needed to evaluate every branch. No assumption about the upper size of a prime in the actual support enters either proof. A positive control constructs 182 compatible cofactor primes attaining abundancy above 3/2 with a 573-digit value of 3m. Direct substitution confirms that this control fails the divisor-sum equation.

    python3 -BI check.py
    g++ -O3 -Wall -Wextra -Werror -std=c++17 verify_three.cpp -lgmpxx -lgmp -o /tmp/erdos470-ten-squarefree
    /tmp/erdos470-ten-squarefree

[Python calculation](check.py) · [Independent C++ calculation](verify_three.cpp) · [Python transcript](python.txt) · [C++ transcript](cpp.txt)

Codex prepared this exclusion for Pascal Wallisch. It covers squarefree multiples of 3 at excess ten.
