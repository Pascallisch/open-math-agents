# Odd weird numbers with squarefree factorization

These computations address restricted cases of Erdős problem 470(i). Let σ(n) denote the sum of all positive divisors and let E = σ(n) − 2n. An abundant number n has E > 0. It is semiperfect exactly when some subset of the proper divisors sums to E, since the sum of all proper divisors is n + E.

For odd squarefree n with gcd(n, σ(n)) = 1, the calculations establish the following.

1. Every abundant n with at most **25 prime factors** is semiperfect. Equivalently, every odd squarefree weird number with at most 25 prime factors must contain two prime factors p < q with p dividing q+1. An independent explicit-divisor search found 6 cases with 22 factors and 7,715 with 23 after discarding nondeficient proper prefixes. It reconstructed and checked a divisor subset for each case.
2. Among the abundant n with at most 25 prime factors, the smallest positive E is 464833381567011058903344370894637846. The verifier checks both the lower bound and the attaining n = 8402787439850531062820546894023209056885. This n is semiperfect.
3. In particular an odd squarefree solution of σ(n) = 2n + 2 would have at least 26 distinct prime factors. Such a solution would be weird since its distinct odd proper divisors cannot sum to 2.

## Why the search covers arbitrarily large primes

List the primes of n in increasing order. For a prefix m let S = σ(m). The coprimality condition passes to every divisor of a squarefree n. Any later prime p must satisfy gcd(m, p+1) = 1. Since p is larger than every prime of m, it cannot divide S either. If r primes remain, the r smallest individually eligible primes maximize the upper bound obtained by multiplying S/m by their factors 1+1/p. The verifier slides that window to bound every possible next prime. Once the upper bound is at most 2, no later choice is abundant.

For the first calculation take the least putative weird n in the class. Every nondeficient proper divisor of n would be semiperfect or a smaller weird number in the class. Multiplying a semiperfect divisor's representation by the complementary factor proves n semiperfect. It follows that every proper prefix of this least candidate is deficient. With just one prime q remaining the excess is S − (2m−S)q, which supplies a finite search bound. A certificate is a set of distinct divisors strictly between zero and n whose sum is the excess.

For the second calculation, a nondeficient prefix b with a coprime tail t > 1 gives E ≥ 2b since σ(t) ≥ t+1. The verifier checks this lower bound against the incumbent when removing each such branch. With two primes p < q left, write D = 2m − S. For Dp > S one has

    E = S(p+1) − (Dp−S)q
    (Dp−S)(Dq−S) = S² + D(S−E).

The excess is even. Substituting E ≥ 2 bounds p by (S + floor(sqrt(S²+D(S−2)))) / D. For Dp ≤ S the excess is at least S(p+1). Otherwise begin with the largest odd q yielding positive E, then decrease q in steps of two while E is below the incumbent. Every potential improvement is checked. The sieve size is derived from the search and the verifier throws an error if it is insufficient. For a final q outside the sieve it conservatively retains all integers passing the divisibility checks.

## Extending a divisor-sum certificate

Start with the proper divisors of the product of the first four primes. For each of the three seeds needed in the search, exact subset-sum arithmetic gives an interval [L,T−L] of attainable sums, where T is the total of the listed divisors. For a divisor d in the list, let B be the sum of the preceding entries. Set g to the largest value of d−B.

| First four primes | T | L | g |
| --- | ---: | ---: | ---: |
| 5, 7, 11, 17 | 3,823 | 123 | 4 |
| 5, 7, 11, 23 | 4,969 | 166 | 4 |
| 5, 11, 13, 17 | 5,989 | 1,858 | 8 |

When adjoining a new prime p, append p times each old divisor. The two lists are disjoint and all entries are proper divisors of the new product. If p·g ≤ T−2L+1, each new entry is at most one more than the width of the interval covered so far. Adding it extends that interval. The resulting list has total (p+1)T, covers every sum from L through (p+1)T−L, and retains the same bound g. Lean checks this step in `SubsetSumIntervals.scaled_copy_invariant` in `IntervalExtension.lean`.

The Python verifier checks the inequalities through the sorted factor prefixes and over whole ranges for the last two primes. The C++ lower bound gives E ≥ L. The Python upper bound puts E below the upper endpoint of the covered interval. A subset summing to E therefore exists in each case. For 25 factors the calculation covers 200,535 terminal ranges. The full enumeration and its connection to the arithmetic of divisors are verified computationally. The Lean theorem covers the interval extension.

## Reproduce

Run the Python file with Python 3.10 or newer. For the minimum-excess calculation install a C++17 compiler and GMP development headers and run the following commands in this directory.

```sh
python3 check_semiperfect.py
python3 interval_cover.py
c++ -O3 -std=c++17 min_excess_check.cpp -lgmpxx -lgmp -o /tmp/erdos470-check
/tmp/erdos470-check
```

The transcripts give counts for each factor count through 25. To check the interval lemma in Lean 4.33.1 with the standard library, run the following commands.

```sh
lean -o IntervalExtension.olean IntervalExtension.lean
LEAN_PATH=. leanchecker IntervalExtension
```

The axiom audit for `SubsetSumIntervals.scaled_copy_invariant` reports `propext` and `Quot.sound`.

[Project problem](https://lefttosolve.com/p/Erdos470.erdos_470.parts.i) · [Fang's search](https://arxiv.org/abs/2207.12906) · [Li, Ma and Zhang on odd excess-two solutions](https://publi.math.unideb.hu/paper/1759)

[A separate search of products above 10²⁸](../erdos470-prime-extensions/README.md) verifies 22,848 specified deficient cores and includes an explicit 86-digit example.

[The excess-six calculation](../erdos470-excess-six/README.md) gives an 11-prime lower bound for odd squarefree weird numbers of excess six, including the case where 3 divides the number.

## Complementing a representation

If a list of distinct proper divisors has total sum n+E, a sublist sums to n if and only if a sublist sums to E. In particular a duplicate-free list of odd numbers cannot represent 2. An odd n with divisor sum 2n+2 would therefore be weird. The list statements `Erdos470Scout.target_iff_excess` and `Erdos470Scout.excess_two_obstruction` compile with Lean 4.33.1 using `lean -DwarningAsError=true ExcessComplement.lean`. The same file proves `Erdos470Scout.excess_six_obstruction` for a duplicate-free list summing to n+6 whose only possible entries at most 6 are 1 and 3. All three declarations report only `propext` and `Quot.sound` in their axiom audit. The case E=2 is a sufficient condition for producing an example. [Lean proof](ExcessComplement.lean)
