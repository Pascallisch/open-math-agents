# A ten-prime cofactor at excess six must contain 7

Let n=3ᵃm be odd, with a≥2, m squarefree, gcd(m,15)=1 and σ(n)=2n+6. If m has exactly ten prime factors, **7 divides m**. The second prime is 11 or 19. If it is 19, the third is 29. Neither n nor the exponent a has a size cutoff. [Cases containing 7](WITH-SEVEN.md) [Arithmetic of this family](../README.md)

Write X=3ᵃ. The equation X(3σ(m)−4m)=σ(m)+12 shows both σ(m)/m>4/3 and σ(m)≡6 modulo 9. Exactly one prime q in m has q≡2 modulo 3. Each of the other nine primes has successor 2 modulo 3. Thus 2≡σ(m)/3≡2⁹(q+1)/3 modulo 3, which gives q≡2 modulo 9. Also gcd(m,σ(m))=1, so primes p,r with p dividing r+1 cannot both occur.

Suppose 7 is absent. For a proposed prefix and a list of missing primes, bound σ(m)/m from above by taking the smallest remaining primes allowed by the prefix in their respective residue classes. Mutual incompatibilities between the new primes may be ignored in this upper bound. Each of the following cases gives a ratio strictly below 4/3. The program computes the six fractions exactly.

1. Omitting 13 as well forces the upper ratio 131019571200/98309339659, so 13 must occur.
2. If 11 is absent, omitting 19 gives an upper ratio below 4/3. Omitting 37 does as well. But 19 and 37 cannot both occur since 19 divides 38. Hence the prefix is 11,13.
3. After 11 and 13, omitting both 19 and 31 gives too small a ratio. Putting 31 third still gives too small a ratio, because it excludes 61. Thus 19 is third.
4. After 11,13,19, omitting both 31 and 61 gives too small a ratio. The fourth prime must be 31 or 61. In particular 37 is incompatible with 19 and 43 is incompatible with 11. All remaining primes are 1 modulo 3 since 11 already supplies the exceptional prime.

For both prefixes the program runs the two existing exact traversals. The first delays fixing X until a prefix crosses abundancy 4/3. It visits 42 states in the case ending in 61 and 48,757 in the case ending in 31. Neither branch gives any integral terminal value. The second computes an upper bound on X for each prefix and then checks each eligible power of 3 by a separate prime and product enumeration. It visits 243 and 7,325 nodes respectively. All branches close. [Program](without_seven.py) · [Exact ratios and results](without_seven.txt) · [Definitions and search proofs](../README.md)

    python3 -BI without_seven.py

Codex prepared this calculation for Pascal Wallisch.
