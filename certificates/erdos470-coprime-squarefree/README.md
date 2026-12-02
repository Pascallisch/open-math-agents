# Odd weird numbers with squarefree factorization

These computations address restricted cases of Erdős problem 470(i). Let σ(n) denote the sum of all positive divisors and let E = σ(n) − 2n. An abundant number n has E > 0. It is semiperfect exactly when some subset of the proper divisors sums to E, since the sum of all proper divisors is n + E.

For odd squarefree n with gcd(n, σ(n)) = 1, the calculations establish the following.

1. Every abundant n with at most 23 prime factors is semiperfect. The search found 6 cases with 22 factors and 7,715 with 23 after discarding nondeficient proper prefixes. It reconstructed and checked a divisor subset for each case.
2. Among the abundant n with at most 25 prime factors, the smallest positive E is 464833381567011058903344370894637846. The verifier checks both the lower bound and the attaining n = 8402787439850531062820546894023209056885. This n is semiperfect.
3. In particular an odd squarefree solution of σ(n) = 2n + 2 would have at least 26 distinct prime factors. Such a solution would be weird since its distinct odd proper divisors cannot sum to 2.

## Why the search covers arbitrarily large primes

List the primes of n in increasing order. For a prefix m let S = σ(m). The coprimality condition passes to every divisor of a squarefree n. Any later prime p must satisfy gcd(m, p+1) = 1. Since p is larger than every prime of m, it cannot divide S either. If r primes remain, the r smallest individually eligible primes maximize the upper bound obtained by multiplying S/m by their factors 1+1/p. The verifier slides that window to bound every possible next prime. Once the upper bound is at most 2, no later choice is abundant.

For the first calculation take the least putative weird n in the class. Every nondeficient proper divisor of n would be semiperfect or a smaller weird number in the class. Multiplying a semiperfect divisor's representation by the complementary factor proves n semiperfect. It follows that every proper prefix of this least candidate is deficient. With just one prime q remaining the excess is S − (2m−S)q, which supplies a finite search bound. A certificate is a set of distinct divisors strictly between zero and n whose sum is the excess.

For the second calculation, a nondeficient prefix b with a coprime tail t > 1 gives E ≥ 2b since σ(t) ≥ t+1. The verifier checks this lower bound against the incumbent when removing each such branch. With two primes p < q left, write D = 2m − S. For Dp > S one has

    E = S(p+1) − (Dp−S)q
    (Dp−S)(Dq−S) = S² + D(S−E).

The excess is even. Substituting E ≥ 2 bounds p by (S + floor(sqrt(S²+D(S−2)))) / D. For Dp ≤ S the excess is at least S(p+1). Otherwise begin with the largest odd q yielding positive E, then decrease q in steps of two while E is below the incumbent. Every potential improvement is checked. The sieve size is derived from the search and the verifier throws an error if it is insufficient. For a final q outside the sieve it conservatively retains all integers passing the divisibility checks.

## Reproduce

Run the Python file with Python 3.10 or newer. For the minimum-excess calculation install a C++17 compiler and GMP development headers and run the following commands in this directory.

```sh
python3 check_semiperfect.py
c++ -O3 -std=c++17 min_excess_check.cpp -lgmpxx -lgmp -o /tmp/erdos470-check
/tmp/erdos470-check
```

The accompanying transcript gives the C++ counts for all factor counts from 2 through 25. These computations use exact integer arithmetic. They have not been formalized in Lean.

[Project problem](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i) · [Fang's search](https://arxiv.org/abs/2207.12906) · [Li, Ma and Zhang on odd excess-two solutions](https://publi.math.unideb.hu/paper/1759)
