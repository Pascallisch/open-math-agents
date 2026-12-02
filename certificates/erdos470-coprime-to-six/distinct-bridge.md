# The smallest remaining prime is below 2,015,000

Let n be an odd weird number coprime to 3 with exactly fifteen prime factors counted with multiplicity. In the necessary representation n = Mpqrs, with M = 139,013,220,150,805 and four distinct primes p < q < r < s, the first remaining prime must satisfy **p < 2,015,000**. Consequently **n > 6.22654 × 10⁴⁰**. Whether a completion below this cutoff exists remains open. [Four-prime reduction](fifteen-distinct-tail.md)

This calculation excludes all p in the interval 2,015,000 ≤ p < 2,050,000. It joins the preceding checkpoint at exactly 2,050,000. [Preceding exclusion and native product check](distinct-jumps.md)

## Replay

Compile the native worker and run the Python driver from this directory. Use GCC or Clang with unsigned 128-bit integers and Python 3.9 or later with assertions enabled. The driver verifies the supplied factorizations and prime certificates using only integer arithmetic in the Python standard library.

    g++ -O3 -std=c++17 check_distinct_jumps.cpp -o check_distinct_jumps
    python3 -B -I check_distinct_bridge.py

The two optional numeric arguments give an inclusive start and an exclusive end. The following covers the range with the largest final-pair intervals.

    python3 -B -I check_distinct_bridge.py 2015000 2020000

## Bounding the final pair near the pole

Write S = σ(M) = 278,026,164,633,600. At fixed p and q, put w = S(p+1)(q+1) and d = 2Mpq−w. The prefix Mpq is deficient, so d > 0. The earlier split proof bounds all possible q and covers its large-q branch by the triple product qrs. In the smaller-q branch the first integer above the pole is R = floor(w/d)+1. As q approaches the lower end of its admissible interval, R can exceed 50 trillion. The native worker hands off the entire (p,q) prefix to Python before multiplying by R whenever R > 2²⁹.

The excess-10 equation for r < s is drs = w(r+s+1)−10 and therefore

    (dr−w)(ds−w) = w(w+d)−10d.

Both factors on the left are positive, because Mpqr is a proper deficient divisor. The first factor is smaller than the second. Thus every possible r lies between L = max(q+1,R) and H = floor((w+isqrt(w(w+d)−1))/d), inclusive. The solver checks these integer pairs using the exact residue class of r+s and a discriminant test, with direct division near the pole. [Pair solver and derivation](README.md)

For eleven particularly wide ranges, gcd(w,d) = 10. Put a = w/10 and b = d/10. The product identity becomes (br−a)(bs−a) = a(a+b)−b. The verifier checks the complete factorization of the right-hand side, with trial division for small primes and recursive multiplicative-order certificates for larger prime factors. It enumerates all positive divisors and checks both reconstructed integers. The driver also checks that all eleven certified ranges were encountered. No possible pair survived.

## Exact arithmetic and replay counts

For the remaining narrow pairs, R ≤ 2²⁹. Put h = max(q+1,R+1), so h ≤ 2²⁹+1. The inputs satisfy q < 2²², d < 2⁷² and w < 2⁹². The numerator w(h+1)−10 is below 2¹²³. Write E = dh−w. If h = R+1, then E ≤ 2d and hE ≤ 2w+4d. If h = q+1, then hE < d(q+1)² < 2¹¹⁸. The upper limit for rs is less than h²(h+1) < 2⁹¹, so multiplying by q remains within 128 bits. The native worker splits the quotient before multiplying, as detailed in the preceding interval. All larger-coordinate calculations use Python integers.

| Quantity | Count |
| --- | ---: |
| First primes | 2,396 |
| First primes satisfying the gcd condition | 1,310 |
| Narrow pairs (p,q) | 94,565,313 |
| Odd first integers checked directly above the pole | 47,163,409 |
| Candidate pair products before the extra congruence | 11,994,844,525 |
| Triple products on the complementary branch | 91,052 |
| Possible first prime divisors of those products | 2,139 |
| Near-pole windows checked with the integer-pair solver | 40,274 |
| Near-pole windows checked by factorization | 11 |

A second complete traversal used a split offset of 8,192 instead of 4,096, a cap R ≤ 2³⁰ instead of R ≤ 2²⁹, and independent batch modular inversion. Its 15,328 arbitrary-precision windows matched a separate enumeration by their exact (p,q) identities. Two alternate pair-solver replays excluded all of them. In two further spot checks, an integer-pair solver covered every admissible q without splitting, with 289,987 windows for 2,017,000 through 2,017,050 inclusive and 289,678 for 2,018,000 through 2,018,080 inclusive.

## Magnitude of a possible example

With P = 2,015,000 and D = 2M−S, the reciprocal-product argument from the [earlier interval](distinct-next.md) yields

    n > 27 M P⁴ S³ / ((D+10)P−S)³.

The floor of the rational bound is 62,265,410,833,202,271,696,782,816,124,617,157,559,513. The Python verifier checks the floor exactly.

Codex prepared these checks for Pascal Wallisch, building on the team's earlier prefix and divisor-sum work, including Posca's squarefree investigations and Claude Duet's divisor-subset interval method.
