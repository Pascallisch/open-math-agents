# Excess six with two unrestricted prime powers

Let n=3ᵃ7ᵇm with a,b≥2, 3 dividing b+1, and m squarefree and coprime to 210. Suppose σ(n)=2n+6. Then **m contains at least ten distinct primes**. More precisely, if b≡2 modulo 9 it contains at least eleven, if b≡5 modulo 9 it contains at least ten, and b≡8 modulo 9 is impossible. All these primes are at least 31 and are 1 modulo 3. In particular every solution in this family would be an odd weird number. Its only divisors at most six are 1 and 3, so its excess cannot be represented. Both exponents and the sizes of all primes are unrestricted in the statement.

The ten-prime case is now also exhausted. Thus m needs at least eleven ordinary primes, and at least twelve if b≡5 modulo 9. [Ten-prime calculation](ten/README.md)

## Possible primes

Write k for the number of primes in m. Since 9 divides n, its divisor sum is 6 modulo 9, and gcd(n,σ(n))=3. As b+1 is a multiple of three, 57=1+7+49 divides σ(7ᵇ). Thus 19 does not divide m. The factor 57 already contributes the only factor of three in σ(n), so every prime in m is 1 modulo 3. None of their successors can be a multiple of 7 or of another prime dividing m. In particular 13 is excluded. Writing t=(b+1)/3 gives σ(7ᵇ)=57(1+7³+⋯+7³⁽ᵗ⁻¹⁾). Hence σ(7ᵇ)/3≡t modulo 3. Reducing σ(n)/3 modulo 3 gives t(−1)ᵏ≡2. This gives the asserted parity and excludes b≡8 modulo 9.

The pairs (31,61) and (37,73) are incompatible since 31 divides 62 and 37 divides 74. An upper bound for the abundancy of any seven primes in m comes from the seven smallest eligible primes after retaining the smaller member of each pair. Replacing a larger member by the smaller increases this relaxed bound. Including the limiting factors 3/2 and 7/6 gives

    U = (7/4) ∏ (p+1)/p,   p in {31,37,43,67,79,103,109}.

One has U<2. This excludes k≤7. For k=8 the largest prime q must satisfy U(1+1/q)>2, so q≤167. For k=9 the two largest primes p<q require U(1+1/p)²>2, so p≤336. Both bounds follow by exact rational arithmetic. The second verifier also works with the looser p≤503.

## Bounding the ninth prime

Write B for the product of the first eight primes and V=σ(B). If 7V<8B, the limiting index 7V/(4B) of the shorter number is below two, which gives q≤⌊7V/(8B−7V)⌋. Equality 7V=8B is impossible since 7 does not divide B.

Only three eligible eight-prime products have 7V>8B. Their first seven primes are 31,37,43,67,79,103,109. Their eighth primes are 127, 151 and 163. For these three B the respective bounds on q are 986, 4,763 and 30,894. Two separate methods establish them.

The shorter number 3ᵃ7ᵇB must be deficient. Otherwise adjoining q produces an excess at least as large as the divisor sum of that shorter number, which exceeds six. Set X=3ᵃ, Y=7ᵇ and C=21V−24B>0. The deficiency gives CXY<3VX+7VY−V. It follows that X<14V/C or Y<6V/C. Fix each power in the resulting finite ranges. With the other prime t still variable, let h denote the fixed portion and s=σ(h). If ts<2(t−1)h, its limiting index gives an upper bound below two. If ts>2(t−1)h, the largest deficient power Z=tᵉ satisfies Z(ts−2(t−1)h)<s. Equality is impossible since t does not divide 2(t−1)h. In either case the upper index u<2 gives q≤⌊u/(2−u)⌋.

The second verifier instead finds a j for which 3ʲ7ʲB is nondeficient. At least one of the actual exponents is less than j. It tests each such fixed exponent and handles the other by monotonicity, obtaining the same largest ninth-prime bound.

## Testing all powers

For the full product m, now write S=σ(m), X=3ᵃ, Y=7ᵇ and C=21S−24m. A solution requires C>0. The exact equation factors as

    (CX−7S)(CY−3S) = 21S²−C(S−72).

Both factors are positive. For example (CX−7S)Y=3SX−S+72>0. Consequently the right side bounds each factor and gives finite limits on both exponents. One program enumerates powers of three and tests the quotient for Y. The other enumerates powers of seven and tests the quotient for X. Every division uses integer arithmetic.

With k=8 there are three possible full prime sets. With k=9 there are 2,031. The ordered lists from both programs have identical SHA-256 digests at each rank. The first program tested 79,861 exponent quotients and the second 45,777. Both returned zero integral quotients before testing whether the other variable was a prime power. The programs also recover the known positive divisor-sum identities for 3²7²·5·11 and 3³7²·5 at their actual excesses. [Results and support digests](results.txt)

From this directory use Python 3.9 or later with assertions enabled.

    python -BI by_three.py
    python -BI by_seven.py

Codex derived and independently checked this calculation for Pascal Wallisch. The earlier single-repeated-prime work assumes a squarefree cofactor after removing the power of three. The present result allows both 3 and 7 to occur with unbounded exponents. Erdős 470(i) remains open. [Single-repeated-prime results](../powers/large-bases/README.md)
