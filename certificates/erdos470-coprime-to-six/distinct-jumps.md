# The smallest of the four distinct primes is below 2,050,000

If an odd weird number coprime to 3 has exactly 15 prime factors counted with multiplicity, it must exceed 6.02037 × 10⁴⁰. The earlier [prefix and multiplicity certificate](fifteen-distinct-tail.md) gives n = Mpqrs with M = 139,013,220,150,805, excess 10 and four distinct primes p < q < r < s. This calculation excludes every first prime in the interval 2,050,000 ≤ p < 2,300,000. The [previous interval](distinct-next.md) starts at 2,300,000.

## Replay

From this certificate directory, compile the pair-product worker with GCC or Clang on a system supporting unsigned 128-bit integers. The Python driver reuses the previous interval's split, triple-product sieve and exact discriminant check. Use Python 3.9 or newer with assertions enabled.

    g++ -O3 -std=c++17 check_distinct_jumps.cpp -o check_distinct_jumps
    python3 -B -I check_distinct_jumps.py

Optional lower and upper arguments specify an inclusive start and exclusive end. For example, the command below reproduces the sample that was also checked using the original arbitrary-precision Python worker.

    python3 -B -I check_distinct_jumps.py 2051000 2051101

| Quantity | Count |
| --- | ---: |
| First primes | 17,129 |
| First primes satisfying the gcd condition | 9,315 |
| Narrow pairs of first and second primes | 545,843,282 |
| Odd integers tested directly above the pole | 271,530,580 |
| Candidate products before the extra congruence | 615,670,662 |
| Triple products on the other branch | 240,094 |
| Viable first prime divisors of those products | 4,903 |

Each of the 13 original staged ranges returned no candidate. The staged implementation used simultaneous modular inverses of q at a fixed p, separating the odd part of the modulus from its power of two. Its checks from 2,100,000 through 2,299,999 enumerated all candidate products directly before the q+1 test, independently of the additional index congruence. The replay uses the ordinary Euclidean algorithm separately at each q. The original Python implementation agreed on all seven counts for 2,051,000 through 2,051,100 inclusive, including 70,368 narrow pairs and 474,680 pair products. Independent direct enumeration also checked the extra congruence on 1,138 test windows.

## Skipping impossible product indices

Write S = σ(M) = 278,026,164,633,600. For fixed p, put a = Mp/5, b = S(p+1)/10, C = 8b, c = −a⁻¹ modulo C, and J = (ac+1)/b. The [split proof](distinct-split.md) shows that the triple product qrs must equal c modulo C. For a narrow pair p,q put w = S(p+1)(q+1), d = 2Mpq−w and r₀ = floor(w/d)+1. After the direct test at r₀, the possible products U = rs are restricted to an interval with r,s ≥ h = max(q+1,r₀+1).

Let F be the first U in that interval satisfying qU ≡ c modulo C and let t₀ = (qF−c)/C. The other products have U = F+Cj with j ≥ 0. The sum-of-divisors equation requires q+1 to divide J+8a(t₀+qj). Since q ≡ −1 modulo q+1, this is the congruence

    8a j ≡ J + 8a t₀   (mod q+1).

The gcd of 8a and q+1 must divide its right-hand side. Otherwise the whole range is impossible. When the divisibility holds, divide by the gcd and invert the coefficient to obtain one residue class of j. This reduces the expensive product scan while covering every candidate. For intervals of twelve products or fewer, the replay tests the divisibility directly. Each surviving product is passed to Python for exact reconstruction of r+s and the discriminant. The resulting r and s must be distinct and at least h. The counter for pair products counts the whole interval before this extra divisibility test.

## Arithmetic and magnitude bounds

The worker enforces 2,050,000 ≤ p < 2,300,000 and p < q ≤ 4,100,000. The supplied split endpoints must lie within the sieve. Here w < 2⁹² and 0 < d < 2⁷⁰, as can be checked at the interval endpoints for d = ((2M−S)p−S)q−S(p+1). The ratio w/d decreases separately in p and q because the abundancy of Mpq does. Substitution of p = q = 2,050,000 bounds h by 62,860,593 < 2²⁶.

The upper product endpoint is floor(hN/E), with N = w(h+1)−10 and E = dh−w. Since h ≥ floor(w/d)+2, E > d and w/d < h, so the endpoint is below h²(h+1) < 2⁷⁹. The program evaluates it as h·floor(N/E) + floor(h·(N mod E)/E). All these operands fit in 128 bits, since N < 2¹¹⁹ and hE < dh² < 2¹²². Also a/b < 2, so J+8a(t₀+qj) = (aqU+1)/b ≤ 2qU+1 fits. Both Euclidean inverses use moduli below 2²², so the residue multiplications fit in 64 bits. The discriminant uses Python integers.

For P = 2,050,000 and D = 2M−S, the [reciprocal-product argument](distinct-next.md) gives

    n > 27 M P⁴ S³ / ((D+10)P−S)³.

Its floor is 60,203,709,741,132,843,265,439,135,665,351,767,699,942. The Python verifier checks this value with integer arithmetic.
