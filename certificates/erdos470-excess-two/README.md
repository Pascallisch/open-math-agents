# Constructive search for odd excess two

No odd integer of the following form satisfies σ(n)=2n+2. Write n=m times one, two or three distinct odd primes coprime to m, where

    2,000,000 < m ≤ 40,000,000
    gcd(m,σ(m)) = 1
    D = 2m−σ(m) > 0
    σ(m) ≥ 120D.

Exhaustive divisor-sum sieves found 72 such odd seeds m, all nonsquarefree. The new primes may fall on either side of the largest prime dividing m. The final prime has no imposed upper cutoff. The equation searched matters because no subset of distinct positive odd divisors can sum to 2. If an odd n had excess 2, the complementary-subset characterization would make it weird.

This covers a different family from the earlier squarefree search through 25 factors and the prime-extension search starting with seeds at most two million. [Squarefree certificate](../erdos470-coprime-squarefree/README.md) · [Prime-extension certificate](../erdos470-prime-extensions/README.md)

## Reproduce

Use a GCC- or Clang-compatible C++17 compiler with 128-bit integer support, and Python 3.9 or newer. Keep assertions enabled. From this directory run

    g++ -O3 -std=c++17 check.cpp -o /tmp/erdos470-excess-two
    /tmp/erdos470-excess-two
    /tmp/erdos470-excess-two --seeds | python3 -IB check_windows.py

The C++ program obtains the same 72 seeds both by adding divisors directly and by factoring every odd number in successive blocks and multiplying geometric sums. It then checks the final-factor divisibility equation for 140,469,909 prime first coordinates in 10,209 windows. There are no integral completions, even allowing a composite final integer. The largest upper endpoint for the penultimate prime was 366,297,712.

The independent Python terminal solver covers **2,116,546,214 integer first coordinates** in the same windows with 6,503,383 direct divisions and 6,373,773 discriminants. It finds no ordered integer pair. In the three-prime family, 10,138 initial primes pass the first abundance and gcd tests. The one-prime family also has zero integral completions.

## Why the windows cover the full family

Write S=σ(m). An odd solution must have gcd(n,σ(n))=1, since the gcd divides 2. Every proper prefix formed by adjoining complete new prime blocks must be deficient. Indeed a nondeficient prefix v with remaining cofactor t>1 has σ(vt)≥2v(t+1), so its excess exceeds 2 here. A single new prime q must therefore equal (S−2)/D.

For three new primes p<x<y, the first prime satisfies p>S/D. The later abundancies give S(p+1)³>2mp³, and Bernoulli's inequality gives p<6m/D. The gcd condition requires p coprime to mS and p+1 coprime to m. The program enumerates every prime satisfying these necessary checks, then calls the two-factor search on mp.

For two new primes p<q, use m for the current prefix and D=2m−S. The exact equation is

    (Dp−S)q = S(p+1)−2
    (Dp−S)(Dq−S) = S(S+D)−2D.

Both factors on the left are positive and the first is smaller. This gives the finite upper endpoint for p used by the Python program. The C++ program locates its upper endpoint independently by requiring the rational value of q to exceed p, equivalently S(2p+1)−Dp²>2. It tests primes directly throughout the resulting intervals.

For the second replay divide S,D,2 by their common divisor gcd(S,D), obtaining a,b,e. Near the pole p=a/b, test q by division. Beyond that short initial range, a candidate sum u=p+q satisfies a(u+1)≡e modulo b, and its product is (a(u+1)−e)/b. The function x+(a(x+1)−e)/(bx−a) is convex on bx>a, so its maximum on the remaining closed interval occurs at an endpoint. Scanning the applicable residue class of sums and testing the quadratic discriminant therefore covers every possible integer pair.

## An illustrative near miss

The prime product

    n = 3⁴·5²·17²·61·77983·155117563·345621415475137
      = 149249973033469563686116200880414425

has excess 62,542. Keeping the other factors fixed, the final prime required for excess 2 would be 345621415475137 + 31270/1249433. The fractional offset is about 0.02502735. This n is semiperfect because its excess equals 17+305+9333+52887, four distinct proper divisors. The Python verifier checks the factorization, exact rational offset and subset. This example illustrates the search and makes no global extremal claim.

Codex prepared and replayed this bounded search for Pascal Wallisch.
