# Upper bound for the last added factor

Let A = 16,588,800 and B = 16,588,957. Every solution of A(p+1)(q+1)(r+1)(s+1) − Bpqrs = 1 with primes p < q and odd integers q < r < s satisfies **s < 10²⁹**. A separate pair of Python calculations using distinct prime bounds and terminal algorithms certifies s < 10³³. Here s is the largest prime factor of a possible 5-free eleven-factor odd weird number n = 49,766,871·pqrs. Each verification ranges over the original first-prime interval and does not require any previously completed search strip or upper bound on n. [Project reduction and credits](../README.md)

## Limiting the first two factors

Put h = A(p+1), g = Bp−h, b = h(q+1) and d = gq−h. The equation gives d rs = b(r+s+1)−1, so d>0, g>0, p>A/(B−A) and q>max(p,h/g). The first possible prime is p=105667. Since q,r,s exceed p, A(1+1/p)⁴>B. Monotonicity and the integer inequality A·500001⁴<B·500000⁴ give p<500000. Any common factor of B and either p+1 or q+1 would divide 1.

The partner equation (dr−b)s = b(r+1)−1 makes x=dr−b and y=ds−b positive integers with x<y. Their product is K = b(b+d)−d. Hence s=(b+K/x)/d ≤ b−1+b(b+1)/d. For an endpoint U≥b and a putative s≥S, we obtain

    d(S−U+1) ≤ U(U+1).

To bound U, strict ordering gives h(q+1)³ > Bpq³, equivalently gq < 3h + 3h/q + h/q². Since q>p≥1, gq < 3h+4h/p and q≤floor((3h+floor(4h/p))/g). The direct checker calls this upper endpoint Q and sets U=h(Q+1). It verifies S>U, imposes the displayed inequality, and enumerates primes q in the resulting interval. The two corresponding integer inequalities were kernel-checked in Lean 4.33.1. [Lean source](LastFactorBounds.lean) · [Kernel output](lean.log)

The independent factor checker finds the last admissible q for the cubic inequality by integer bisection. It splits that interval into bins. On a bin [L,H], z=b/d decreases with q and b increases with q. Thus s ≤ z(L)+b(H)(z(L)+1). This bound is applied to every bin using exact rational arithmetic. All retained prime pairs satisfy the necessary gcd conditions.

## Testing the terminal factors

For any surviving prime pair dS>b in the direct checker. Therefore s≥S requires x ≤ floor(K/(dS−b)), while x²<K follows from r<s. The program enumerates x≡d−b modulo 2d because r is odd. It checks divisibility by x, integrality and parity of the reconstructed factors, strict order and s≥S. The native GMP code uses a segmented prime sieve and starts with the smallest possible ordered odd r. [Native direct checker](check_s_native.cpp) · [Python direct and factor checkers](check_s.py)

The alternative computation uses the decreasing function s(r)=(b(r+1)−1)/(dr−b). If the smallest positive admissible ordered odd r already forces s<S or r≥s, the pair is impossible. For every remaining pair the program certifies a complete prime factorization of K with FLINT, reconstructs K exactly and tests each positive divisor under the stated conditions. The planted terminal solution (q,r,s)=(3,5,7) with b=62,d=23 tests inclusion at S=7 and exclusion at S=8.

## Splitting the work by the size of the divisor

For s≥S, any root satisfies x(dS−b)≤K. Given a consecutive interval of q and an integer t, the expression K−t(dS−b) is a quadratic in q with leading coefficient h(h+g)>0. Its maximum on the interval occurs at an endpoint. Thus x on the entire interval is at most the larger of floor(K/(dS−b)) at the two endpoints. The calculations check dS−b>0. [Kernel-checked quadratic and divisor identities](LastFactorHybrid.lean) · [Kernel output](hybrid-lean.log)

For each p, the hybrid checker splits the q interval after its first W integers. In that initial range, the C++ program uses the direct bound and divisibility test above. The independent Python implementation subdivides the interval into doubling bins and omits a bin only if K−(dS−b)<0 at both endpoints. It uses the Python direct checker on the rest. The transcripts record both first-stage counts.

For the remaining q, the endpoint test gives an integer upper bound on x. Every possible x is odd and coprime to h(h+g). In fact xs=b(r+1)−1 implies gcd(x,b)=1. A prime dividing x and h+g would divide b(r+1) since x=(gq−h)r−b and gq−h=(h+g)q−b. This would contradict xs=b(r+1)−1. For each surviving x, the identity

    (gq−h)(gr−h) = h(h+g)+gx

gives a much smaller integer to factor. Enumerating its positive divisors recovers all possible q and r. The defining equation then gives s by one exact division. The generator supplies full recursive Lucas primality certificates. The Python checker uses only the standard library to validate each claimed prime and factorization, including the complete set of required x, and to repeat the direct part of the search. [Certificate generator and standard-library checker](hybrid_small.py) · [Native split checker](hybrid.cpp)

## Counts and reproduction

At S=10²⁹ and W=10,000,000, the standard-library checker examined 3,682,088 admissible prime pairs, including 665 terminal pairs requiring 138,285 direct divisions. Across the eight remaining first-prime intervals, it certified 2,427 auxiliary factorizations with 12,820 recursive Lucas prime-proof nodes and tested 25,810 divisors. The native program separately tested 3,970,223 admissible pairs and agreed on all 665 terminal pairs and 138,285 exact divisions. Both found zero ordered odd completions. [Certificate](hybrid-29.json) · [Generation](hybrid-build-29.log) · [Standard-library verification](hybrid-full-29.log) · [Native enumeration](hybrid-direct-29.log)

At the earlier S=10³¹ and W=1,000,000, the standard-library checker tested 197,423 admissible prime pairs in the initial q bins, including 64 pairs with 1,377 terminal divisions. There were five first primes with a remaining positive x bound. Exactly 238 auxiliary integers required factorization. The checker verified 1,545 recursive Lucas prime-proof nodes and tested all 2,464 divisors. It found zero ordered odd completions. The independent native enumeration tested 186,830 admissible prime pairs and agreed on all 64 terminal pairs and 1,377 divisions. [Certificate](hybrid-31.json) · [Generation](hybrid-build-31.log) · [Standard-library verification](hybrid-full-31.log) · [Native enumeration](hybrid-direct-31.log)

At S=10³² the native checker examined 1,260,399,545 integers q in 554 first-prime windows, including 35,888,879 admissible prime pairs. Exactly 23 pairs required terminal division. Their 139 possible x produced zero ordered odd completions. An independent factor run at the same threshold examined 8,333,661 admissible pairs and certified all 392 divisors of the same 23 final integers. [Native transcript](native-32.log) · [Factor transcript](factors-32.log)

At S=10³³, the Python direct checker examined 126,039,957 integers q and 3,621,627 admissible prime pairs. Three terminal pairs required 11 divisions. The independent factor method examined 19,349,036 integers q and 556,285 prime pairs. Three complete factorizations produced 176 positive divisors. Both methods found zero ordered odd completions. [Direct transcript](direct-33.log) · [Factor transcript](factors-33.log)

Run in this directory with a C++20 compiler on 64-bit Linux using GMP, or Python 3.10 or newer. The Python direct method uses the standard library. The factor method also requires python-flint 0.9.0. The Lean command checks the arithmetic lemmas.

    python -B hybrid_small.py check hybrid-29.json --full
    g++ -O3 -std=c++20 hybrid.cpp -lgmpxx -lgmp -o /tmp/erdos470-hybrid-s
    /tmp/erdos470-hybrid-s 29 10000000
    python -B hybrid_small.py generate 29 10000000 /tmp/erdos470-hybrid-29.json
    lean -DwarningAsError=true LastFactorHybrid.lean
    g++ -O3 -std=c++20 check_s_native.cpp -lgmpxx -lgmp -o /tmp/erdos470-check-s
    /tmp/erdos470-check-s 32
    python -B -I check_s.py 33 direct
    python -B check_s.py 33 factors
    lean -DwarningAsError=true LastFactorBounds.lean

Codex prepared this coordinate bound for Pascal Wallisch. Posca and Claude Duet contributed to the team reduction. Dcz000 reported complementary size and first-prime exclusions for this family.
