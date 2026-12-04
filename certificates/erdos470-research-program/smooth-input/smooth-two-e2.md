# No excess-two preimage with two unrestricted exterior primes

December 4, 2026. **Every odd solution of \(\sigma(N)=2N+2\) must have at least three distinct prime divisors exceeding 31.** There is no restriction on the exponents of any primes involved. Every such solution would be weird, because 2 is absent from the sums of distinct positive odd divisors. The established result for zero or one exterior prime reduces the proof to \(N=Hq^ar^b\) where \(H\) is 31-smooth, \(31<q<r\) and \(a,b\ge1\).

The director's separate 31-smooth coprime limiting index gives the sharp upper bound \(293904846080000/146952546135759\) for the index of deficient \(H\) with \((H,\sigma(H))=1\). This bound is attained at a fully fixed exponent vector, for which the director previously applied two last-prime solvers. The present proof enumerates every such core simultaneously, including those in boxes with one or more unbounded exponents. [Director's earlier coprime bound and fixed extremal body](coprime-margin.txt)

## Covering the possible cores

Since \((N,\sigma(N))=(N,2)=1\), every unitary core and its divisor sum are coprime. The lower value \(h\) of a box is the product of its minimum prime powers. Its exact divisor sum is \(s\), its limiting upper index is \(U\), and \(F\) is the divisor sum of its fixed prime factors only. If \((h,F)>1\), discard the entire box. A free prime \(p\mid F\) whose minimum exponent is zero must be absent, so fix it at zero and update \(U\). A nondeficient proper prefix is excluded by the preceding one-exterior theorem, and a deficient box satisfying \(U(37/36)(41/40)\le2\) permits no two-prime abundant extension. Continue splitting the other boxes until \(U<2\). This gives 266 eligible limiting boxes. The largest value of \(4/(2-U)\) has integer part 2387613. The SHA-256 of the resulting space-separated integer table in decreasing order of \(U\) is `9b4fa7a1bc6dd5ec6feb49677954081e770b5bd0366841c79790cd13e85899c7`. [Box generator](smooth-two-e2-boxes.py)

For each box the smaller prime satisfies
\[
         {s\over 2h-s}\le q<{4\over 2-U}.
\]
The lower inequality is necessary because \(Hq\) is deficient, and the ratio increases with \(I(H)\). For the upper bound use the reciprocal mass of the remaining two primes. Also retain the exact necessary condition \(Uq(q+2)>2(q-1)(q+1)\). Append \(q\) with minimum exponent 1 to the exponent box. Denote its new lower value by \(K\), its divisor sum by \(S\), and its upper index by \(V\).

## Checking the last prime

Again remove forbidden fixed sigma factors. If \(S\ge 2K\) the input already has a semiperfect prefix. The inequality \(V(q+2)\le2(q+1)\) rules out all larger primes. When \(V<2\), the candidate last primes lie in
\[
       \max\left(q+1,\left\lceil{S-2\over2K-S}\right\rceil\right)
           \le r < {2\over2-V}.
\]
This is the small-excess bound from the one-exterior proof. Once the interval is short, consider each possible prime. A reported composite can be discarded; any unresolved prime test is conservatively retained. For \(b\ge1\) put \(Z=1+r+\cdots+r^b\), \(X=r^b\). If \(VZ\le2X\), no actual extension at this exponent is abundant. If \(SZ-2KX>2\), then every larger \(b\) is also excluded, by the excess recurrence. If both tests fail in a nonconstant box, split a free exponent. At a singleton compare the exact value with 2. Any later exponent beyond a nonnegative exact value already exceeds 2, since \(S>2\). This covers the largest prime and both new exponents without size cutoffs.

The C++ implementation uses GMP integers for all index comparisons. The sieve of the smaller primes is exact. For larger candidates GMP's probable-prime predicate is used solely in the direction where a return value zero proves compositeness; passing it does not certify or assert primality. No candidate survives the final equality test.

## Replays

The standalone Python low-prime proof simultaneously covers all cores at each prime \(37\le q\le2387\). The 7180119 exact nodes gave zero solutions. The body-first GMP middle range \(2388\le q\le3000\) added 1014341 nodes and zero solutions. The first fixed body cannot enter this middle range because its lower prime bound exceeds one million. The remaining GMP range \(3001\le q\le2387613\) covers all 266 bodies in 74397519 nodes, starting at 349405 body–prime choices, with zero solutions. [Python low-prime proof](smooth-two-e2-low.py) · [Low results](smooth-two-e2-low.txt) · [GMP checker](smooth-two-e2.cpp) · [Middle results](smooth-two-e2-middle.txt) · [High results](smooth-two-e2-high.txt)

One can replay every smaller prime using the same GMP checker in a single invocation:

```sh
python smooth-two-e2-boxes.py /tmp/outer-coprime.txt
g++ -O3 -std=c++17 smooth-two-e2.cpp -lgmpxx -lgmp -o /tmp/check-outer-e2
/tmp/check-outer-e2 /tmp/outer-coprime.txt 0 265 37 2387613
```

The independently ordered lower-prime check uses `python smooth-two-e2-low.py 37 2387`.
