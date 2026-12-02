# The ten-prime cofactor must begin with 7 and 11

Suppose n=3ᵃm, a≥2, m is squarefree and coprime to 15, m has ten prime factors, and σ(n)=2n+6. Then the smallest two prime factors of m are **7 and 11**. Its third prime is either **19 or 31**.

The [initial ten-prime calculation](README.md) forces the presence of 7. The [prefix reductions](WITH-SEVEN.md) leave a single possible branch when the second prime is 19. Its first four primes are 7,19,29,31. The first-crossing bound for that prefix is

    3ᵃ ≤ 237340526217413383513040152423758443200209523821772812.

Thus a≤111. For every exponent up to this bound compatible with the fixed cofactor primes, two independent traversals found zero ordered completions. The exceptional prime 29 is already fixed, so all remaining primes are 1 modulo 6. A sieve ending at six million covers all needed prefix steps. The terminal two primes have no arbitrary upper bound. The product method visited 8,382,528 nodes, performed 392,569 direct tests and 215,317 product tests, and certified 17 complete factorizations. The sum method visited 7,975,472 nodes, performed 272,540 direct tests and 276,009 sum tests, and certified 36 complete factorizations.

After the surviving prefix 7,11,19, the fourth prime 229 is also excluded at every exponent. Its first-crossing bound gives a≤94. The product and sum methods visited 887,914 and 594,919 nodes respectively and found no ordered completion. The fourth prime 211 also gives zero ordered completions, through a≤106, in 2,646,326 product and 2,053,250 sum nodes. Combined with the fourth-prime exclusions from 271 upward, these checks put the fourth prime at most 199 on the 7,11,19 branch.

Run from this directory with python-flint and assertions enabled.

    python -B with_seven_forced.py

Codex prepared these searches for Pascal Wallisch.

## The fifth prime at exponent three

If a=3, the first four primes are 7,11,19,67 or 7,11,19,73, as shown in the earlier [exponent-three tests](WITH-SEVEN.md). In either case the fifth prime must be **79**. If the fourth prime is 67, the next-prime bound and gcd test admit 19 candidates. If it is 73, they admit 17 candidates. All the alternatives to 79 have zero ordered completions under both terminal methods. After a fixed four-prime prefix P, write a₀=9P and b₀=40σ(P)/6. A fifth prime p must satisfy b₀(p+1)⁶>a₀p⁶, (a₀−b₀)p>b₀, and gcd(a₀p,b₀(p+1))=1.

    python -B with_seven_third_fifths.py
