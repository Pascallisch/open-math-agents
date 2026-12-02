# The first two of nine squarefree cofactor primes at excess six

Suppose n=3ᵃm is odd, a≥2, m is squarefree and coprime to 15, m has exactly nine prime factors, and σ(n)=2n+6. Then **the least prime factor of m is 7, and the second is either 19 or 23**. The completed nine-prime search subsequently excluded every such cofactor. [Full proof and replays](nine/COMPLETE.md) There is no upper bound on n or a in this argument. Two subsequent computations exclude the second prime 23 and then force 23 and 31 in third and fourth place after 7 and 19. [Four-prime prefix and reproducible checks](nine/README.md)

Put X=3ᵃ. The identity X(3σ(m)−4m)=σ(m)+12 gives σ(m)/m>4/3. It also gives σ(m)≡6 modulo 9. Thus exactly one prime q in m satisfies q≡2 modulo 3. The other eight primes are 1 modulo 3, and the product of their successors is 1 modulo 3 because 2⁸≡1 modulo 3. Consequently (q+1)/3≡σ(m)/3≡2 modulo 3, so q≡5 modulo 9. Since gcd(n,σ(n))=3 and 3∤m, the cofactor m is coprime to σ(m). In particular it cannot contain both p and r when p divides r+1.

For a squarefree support the exact abundancy is the product of (p+1)/p. These factors decrease with p. To bound a proposed family from above, take its smallest allowed exceptional prime q and the smallest allowed ordinary primes. Ignoring mutual compatibility can only increase this upper bound.

* Suppose 7 is absent. The exceptional prime is at least 23. If either 19 or 37 is also absent, take 23 and the eight smallest remaining ordinary primes. The respective upper ratios are 391187005440/303036005753 and 7617852211200/5757684109307. Both are below 4/3. Thus 19 and 37 would both divide m, contradicting 19∣38. This forces 7.
* With 7 present, every other prime must have successor coprime to 7, excluding 13 and 41. Suppose the second prime were at least 31. The exceptional prime is then at least 59, and there are seven other ordinary primes besides 7. Omitting 31 gives the upper ratio 56302986854400/43113206183033. Omitting 61 gives 29059606118400/21909990027443. Both are below 4/3. This would force 31 and 61 together, contradicting 31∣62. Below 31 the only admissible remaining primes are 19 and 23.

The small program generates the primes and checks all four products with exact rational arithmetic. [Rational checks](nine_prefix.py) · [Equation and gcd calculation](README.md)

    python3 -BI nine_prefix.py

Codex prepared this argument for Pascal Wallisch. It applies to a repeated power of 3 with a squarefree cofactor.
