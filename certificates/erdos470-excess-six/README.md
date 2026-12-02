# Odd squarefree weird numbers of excess six

An odd squarefree weird number with σ(n)−2n = 6 would have **at least 11 distinct prime factors**. This is a computational exclusion for one excess, with no magnitude bound.

If 5 divides n, the two distinct proper divisors 1 and 5 sum to 6. Their complement sums to n. If neither 3 nor 5 divides n, the abundancy σ(n)/n of a squarefree number with at most ten prime factors is bounded above by the product of (p+1)/p for the first ten primes starting at 7. That product is 17791687065600/10141675450907 < 2.

The remaining case has n = 3m with m squarefree and coprime to 15. Since σ(3m) = 4σ(m), the equation becomes 2σ(m) = 3(m+1). Both m = 1 and prime m fail by direct substitution. The accompanying verifier exhausts m with two through nine distinct prime factors.

## Completeness of the finite search

The equation implies gcd(m,σ(m)) = 1, since any common prime divisor would divide 3 and m is coprime to 3. For a sorted prefix b of m, a later prime p must therefore satisfy gcd(b,p+1) = 1. The verifier bounds the remaining product of (p+1)/p using the smallest individually eligible primes, shifting the window to bound every possible next prime.

Write S = 2σ(b) and D = 3b−S. Each nonempty proper prefix must have D > 0. In fact, if S ≥ 3b and t > 1 is the complementary factor, then 2σ(bt) ≥ 3b(t+1) > 3bt+3. The empty prefix also has D = 1. With the final two primes p < q still to choose, the equation factors as

    (Dp−S)(Dq−S) = S² + D(S−3).

Both factors on the left are positive. Their order and product bound p. Each possible p gives at most one q through (Dp−S)q = S(p+1)−3. The verifier checks short intervals directly and enumerates divisors of the right-hand side for long intervals. It checks each factorization by multiplication and a recursive full-order Lucas primality certificate. Only a prime pair would give a candidate.

For nine factors of m there are 10,915 nonempty terminal intervals. The Python run used divisor enumeration in 10,394 and found zero prime pairs. An independent replay used a prime sieve through 3,000,000 and separately checked the large parts of 420 intervals, with the same result.

## Reproduce

Run `python3 check_six.py` with Python 3.10 or newer and SymPy. Each line gives the number of factors of m, the number of terminal intervals, the number searched by factorization, and the number of solutions found. See [the recorded transcript](transcript.txt).
