# Three large primes in the repeated-three excess-six family

Let n=3ᵃm with a≥2, where m is odd, squarefree, and coprime to 15. **If σ(n)=2n+6, at least three distinct prime factors of m exceed 211.** This covers every exponent of 3, every possible number of prime factors in m, and all sizes of the two largest primes. Any integer satisfying the equation in this family would be odd weird. The only divisors at most 6 are 1 and 3, which cannot represent the excess. [Earlier lower bounds on the number of prime factors](../ten/README.md)

If m has at most one prime factor, the abundancy index is less than (3/2)(8/7)<2. Otherwise write m=Bpq with p and q its two largest primes, p<q. A counterexample to the new restriction would have every prime divisor of B at most 211. The case B=1 is included. Two independent programs exhaust these B, with no preset cutoff on a, p or q. The recorded runs split at ceiling 199. The second run needs only B containing the one prime 211 in the interval (199,211].

## Arithmetic and bounds

Write I(n)=σ(n)/n. Each proper prefix 3ᵃB and 3ᵃBp of a putative solution is deficient. Indeed if h=3ᵃBp had σ(h)≥2h, then the excess of hq would be q(σ(h)−2h)+σ(h)>6. Nondeficiency of the earlier prefix would imply nondeficiency of h.

Set X=3ᵃ, V=σ(B). One has gcd(B,V)=1, since that gcd divides the excess 6 and B is odd and coprime to 3. Also 9 does not divide V because 9 divides n and σ(n)≡6 modulo 9. The same two tests apply to H=Bp and S=σ(H)=V(p+1). Already at a=2, the prefix has index 13V/(9B). An index at least two makes every completion impossible.

The index of 3ᵃB is (3X−1)V/(2XB), increasing in X. When 3V<4B, its limiting value U=3V/(2B) is strictly below two. When 3V>4B, deficiency requires X(3V−4B)<V. Take the index U at the largest admissible power of three. Equality 3V=4B is impossible because B is coprime to 3. In either case a completion requires

    U(1+1/p)² > 2.

This is an upper bound on p for every fixed B. The Python program uses the quadratic root. The C++ program independently uses (1+1/p)²≤1+3/p to obtain a larger, simpler integer ceiling.

Once B and p are fixed, set C=3S−4H. The excess equation is exactly

    X(Cq+3S) = S(q+1)+12.

Here C cannot vanish because 3 does not divide H. If C>0, deficiency of 3ᵃH requires X≤⌊(S−1)/C⌋. If C<0, the right-hand side of the displayed equation is positive, so Cq+3S is a positive integer and q≤⌊(3S−1)/(−C)⌋. It follows that X≤S(q+1)+12. Thus the Python program has a finite bound on the power of three in both cases. For each X it checks the exact quotient

    q = (3SX−S−12)/(S−CX).

The C++ calculation reverses the two choices. Let P be its coarse upper bound on p at the current B and put S₀=V(P+1). The preceding arguments give X≤S₀(3S₀+1)+12 for either sign of C. It loops over powers of three first. Set h=XB, s=σ(h), D=2h−s. The remaining primes must satisfy

    (Dp−s)(Dq−s) = 2hs−6D.

The left factors are positive by prefix deficiency. The first is smaller than the second. This supplies both endpoints for an independent prime scan and tests q by exact division. The program divides common factors out of the coefficients first. It independently enumerates B by observing that at most one prime factor can be 2 modulo 3 and that factor cannot be 8 modulo 9. Otherwise 9 would divide V.

## Reproduction

The Python runs tested 102,787,863 exact exponent and penultimate-prime combinations. The independent C++ runs tested 59,378,341 penultimate primes after first choosing B and the exponent. Both returned zero integral last primes. Their bounds and enumeration orders differ. The controls use the odd abundant integers 945 and 3465 to exercise the algebra with different signs of C and different positive excesses. [Full transcripts](results.txt)

From this directory use Python 3.9 or later with assertions enabled, and C++17 with GMP and 64-bit unsigned long.

    python -BI by_prime.py 199
    python -BI by_prime.py 211 --above 199
    g++ -O3 -std=c++17 -Wall -Wextra -Werror by_exponent.cpp -lgmpxx -lgmp -o /tmp/erdos470-large-bases
    /tmp/erdos470-large-bases 199
    /tmp/erdos470-large-bases 211 199

Codex derived the exponent elimination and independently checked the two enumerations for Pascal Wallisch. The method complements the team's earlier fixed-rank analysis of this family. The existence of an odd weird number remains open.
