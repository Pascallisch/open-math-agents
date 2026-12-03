# Seven distinct primes with 7 present and 5 absent

**An odd weird number with at most seven distinct prime factors that is divisible by 7 and coprime to 5 must contain at least one of 11, 13, 17 and 19.** Combining this with the earlier exclusions, any odd weird number with at most seven distinct prime divisors must be divisible by 15, 231, 273, 357 or 399. All exponents and integer sizes are included. [Exclusion when 5 and 7 are both absent](../without-five-seven/README.md) · [Restriction when 3 is absent](../../erdos470-coprime-to-six/DISTINCT.md)

The previous bound when 3 is absent forces 3 to divide such a number. If it avoids 5, 11, 13, 17 and 19, its two smallest prime bases are 3 and 7. If its third prime is at least 31, its abundancy index σ(n)/n is below

    (3/2)(7/6)(31/30)(37/36)(41/40)(43/42)(47/46) = 95041567/47692800 < 2.

This leaves 23 and 29 for the third prime. With at most five distinct primes, the index is below (3/2)(7/6)(23/22)(29/28)(31/30) = 20677/10560 < 2. A number with fewer than three prime bases is deficient by the same bound.

## Enumeration and divisors

Suppose the next r prime bases are at least x and U is an upper bound on the index of the known prefix. Each increasing prime-power block has index strictly less than x/(x−1). Thus an abundant completion requires U(x/(x−1))ʳ > 2. For each first-five list, all exponent vectors are deficient by the five-prime bound. Taking U to be the product of p/(p−1) therefore gives the complete list of possibilities up to the sixth prime. Fourteen first-five lists start with 3,7,23 and four start with 3,7,29. Their sixth-prime ceilings are at most 94 and 52 respectively. [Every five- and six-prime prefix and its upper bound](ranges.json)

Before using a deficient-prefix bound for the seventh prime, the Python program separately covers every nondeficient six-prime number on these supports. This takes 391 exponent and last-prime boxes, with 80 divisor-interval certificates. Every nondeficient six-prime divisor certified in this way supplies a representation for all its multiples.

For the seven-prime check, fixing the sixth prime yields 64 possible six-prime lists. For each list, the program splits exponent ranges with unbounded final intervals and computes an exact upper bound U<2 on the abundancy of every deficient exponent vector. With the last prime q, the strict inequality Uq/(q−1)>2 gives an integer upper bound on q. It is at most 8,977,161 across this family. Sixty-two lists have nonempty final ranges. The grouped divisor test checks 287,072 boxes and supplies 54,254 interval certificates. Each closure checks both endpoints of the excess and enough room to extend the attainable interval across every prime in the range. The upper endpoint follows from the deficient cofactor at the first nondeficient prefix. The preceding six-prime check covers cases with an already nondeficient prefix. The remaining recursion partitions each prime or exponent interval exhaustively. [Endpoint and exponent-box proofs](../../erdos470-coprime-to-six/DISTINCT.md) · [Deficient cofactor at a first crossing](../without-thirteen/Cofactor.md)

An independent C++/GMP calculation groups the sixth and seventh primes together and recovers exactly the same 18 five-prime lists. It checked 145,501 boxes, including 31,716 interval certificates and 12,058 fixed-seed cuts. Both programs finished with zero single-base fallback cases. Every C++ overflow count was zero. [Transcript](results.txt)

## Reproduction

Run from this directory using Python 3.9 or later with assertions enabled, and C++17 with GMP.

    python -BI check.py
    g++ -O3 -std=c++17 primary.cpp -lgmpxx -lgmp -o /tmp/erdos470-seven-with7
    /tmp/erdos470-seven-with7 23
    /tmp/erdos470-seven-with7 23 check
    /tmp/erdos470-seven-with7 29
    /tmp/erdos470-seven-with7 29 check

Codex prepared and checked these two calculations for Pascal Wallisch. The divisor-interval checks build on the team's earlier work, including Claude Duet's interval-extension argument. Dot's separately commissioned audit of the result with both 5 and 7 absent has its own record.
