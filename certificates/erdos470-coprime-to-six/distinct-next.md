# The smallest remaining prime is below 2,300,000

Suppose an odd weird number coprime to 3 has exactly fifteen prime factors counted with multiplicity. Write it as n = Mpqrs, where M = 139,013,220,150,805 is the fixed eleven-factor prefix, its divisor sum is S = 278,026,164,633,600, and p < q < r < s are four distinct primes. Then p < 2,300,000 and n > 5.00265 × 10⁴⁰. Whether the remaining primes can complete an example is open. [Reduction to four distinct primes](fifteen-distinct-tail.md)

The preceding certificates cover every p ≥ 2,800,000. The new calculation checks all p in the adjacent interval 2,300,000 ≤ p < 2,800,000. Both verifiers allow unbounded final primes when setting up their finite integer tests. [Earlier interval and split proof](distinct-split.md)

## Replay

Compile the narrow-interval worker with GCC or Clang on a platform supporting unsigned 128-bit integers. Run the Python driver with assertions enabled.

    g++ -O3 -std=c++17 check_distinct_narrow.cpp -o check_distinct_narrow
    python3 -B -I check_distinct_next.py

To replay a subinterval, pass its inclusive lower and exclusive upper endpoints. The following command covers the first 50,000 integers.

    python3 -B -I check_distinct_next.py 2300000 2350000

The complete calculation considered 33,851 primes p and retained 18,510 after the initial gcd test. These were divided into ten consecutive intervals of width 50,000.

| Check | Count |
| --- | ---: |
| Narrow pairs (p,q) | 547,232,433 |
| Odd first integers above the pole | 270,875,010 |
| Candidate products of the last two factors | 55,729,772 |
| Candidate triple products on the complementary branch | 256,377 |
| Potential first factors of those triple products | 5,165 |

The previous all-Python verifier independently completed the three intervals from 2,650,000 through 2,799,999. It also agreed with the native calculation on every counter for 2,360,000 through 2,360,500, including 855,583 narrow pairs and 125,908 candidate products. Both implementations use the existing exact triple-product check on the complementary branch.

## The native pair-product calculation

Keep the notation from the split proof. For fixed p take m = Mp, W = S(p+1), a = m/5, b = W/10 and c = −a⁻¹ mod 8b, represented in [0,8b). The product qrs must equal c modulo 8b. The Python driver keeps the original threshold that splits the q interval. The larger-q branch uses the existing triple-product sieve. The native worker checks the smaller-q branch.

For each eligible q put w = W(q+1), d = 2mq−w, and r₀ = floor(w/d)+1. If r₀ > q is odd, check whether (w(r₀+1)−10)/(dr₀−w) is an odd integer larger than r₀. Otherwise, or after that case is excluded, any remaining pair r < s must have both factors at least h = max(q+1,r₀+1). The previous inequality for U = rs gives

    h² ≤ U ≤ floor(h[w(h+1)−10]/(dh−w)).

To find all U in this interval with qU ≡ c modulo 8b, compute k = −c(8b)⁻¹ modulo q, with 0 ≤ k < q. Then (c+8bk)/q is the least nonnegative representative of U modulo 8b. This uses an inverse modulo the small prime q. The program tries each U in range in that class.

For such a product, t = (qU−c)/(8b) is an integer. Precompute J = (ac+1)/b once per p. The exact quantity (a q U+1)/b is J+8at. If q+1 divides this quantity, Python rechecks the equality using arbitrary precision. With V = (J+8at)/(q+1), a pair would satisfy r+s = V−U−1. The driver tests the discriminant, its parity and the lower bound h. No pair survived.

## Arithmetic bounds

The native interval uses 2,300,000 ≤ p < 2,800,000 and p < q ≤ 4,100,000. The cutoff computation checks that the sieve covers all q requested by the driver. The fixed product and prime limits imply w < 2⁹² and 0 < d < 2⁷², because d = ((2M−S)p−S)q−S(p+1). The ratio w/d decreases separately in p and q on this domain because the prefix abundancy (S/M)(1+1/p)(1+1/q) decreases, and w/d is the increasing function x/(2−x) of that abundancy. Evaluating at p=q=2,300,000 shows that h < 2²⁴ throughout.

For the upper endpoint let N = w(h+1)−10 and E = dh−w. Because h ≥ floor(w/d)+2, E>d and w/d < h. Thus N < 2¹¹⁷ and floor(hN/E) < h²(h+1) < 2⁷³. The program evaluates this endpoint as h·floor(N/E) + floor(h·(N mod E)/E). The second numerator is below dh² < 2¹²⁰. The products qU and J+8at = (a q U+1)/b are also within 128 bits since a/b<2. Computing k uses q<2²², so its residue multiplication fits in 64 bits. Python handles the discriminant and the construction of c and J.

## Size of a remaining example

Put A = (2M−S+10)/S and x = 1/p. The four prime reciprocals sum to at most A. The arithmetic-geometric mean inequality on the other three gives M/n ≤ x(A−x)³/27. This right-hand side decreases for x > A/4. With P = 2,300,000, we have x > 1/P > A/4, so

    n > 27 M P⁴ S³ / ((2M−S+10)P−S)³.

The exact floor is 50,026,554,991,922,501,584,517,929,859,551,194,888,094. The driver verifies this value with integer arithmetic.

Codex prepared this calculation for Pascal Wallisch. It builds on the team's earlier prefix reduction and split verifier, including Posca's squarefree investigations and Claude Duet's divisor-subset interval work.
