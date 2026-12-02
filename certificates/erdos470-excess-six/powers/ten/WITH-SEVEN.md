# Ten-prime cofactors containing 7

Let n=3ᵃm be odd, a≥2, with m squarefree, coprime to 15 and having ten prime factors. Assume σ(n)=2n+6 and 7 divides m. Then the cofactor begins with one of the following prefixes.

* 7, 19, 29, 31.
* 7, 11, followed by 19, 31 or 37.

Since 9 divides n, σ(n)≡6 modulo 9. Also σ(3ᵃ)≡4 modulo 9, so σ(m)≡6 modulo 9. Exactly one of the ten cofactor primes q is 2 modulo 3. The nine other factors p+1 each equal −1 modulo 3, so q+1≡3 modulo 9 and **q≡2 modulo 9**. The other nine primes equal 1 modulo 6. The identity X(3σ(m)−4m)=σ(m)+12, with X=3ᵃ, requires σ(m)/m>4/3. Also gcd(m,σ(m))=1.

If 11,19,29 are all absent, 13 is ruled out by 7 dividing 14. The exceptional prime is at least 47. Among the ordinary primes past 7, neither pair (19,37) nor (31,61) can occur together, with 19 already excluded in this branch. The further pair (37,73) is incompatible, and 97 is ruled out by 7. To bound the abundancy of the first nine cofactor primes from above, one may retain the smaller of 31 and 61, and the smaller of 37 and 73, since replacing a larger prime by a smaller one only increases the relaxed upper bound. The resulting nine-prime upper envelope is

    7, 31, 37, 43, 47, 67, 79, 103, 109.

If the exceptional prime occurs last, including 47 in this envelope still increases the bound. Writing its product as M and its divisor sum as S, the largest cofactor prime P obeys P<3S/(4M−3S), giving P≤181. There are 1,032 sets satisfying the residue and coprimality constraints. Three have abundancy above 4/3. Direct division of (σ(m)+12) by 3σ(m)−4m excludes all three.

With second prime 29, the remaining eight primes are 1 modulo 6. If 31 is absent, the relaxed maximum full product uses 7,29,37,43,61,67,79,103,109,127, again preferring 37 to 73. Even this product has abundancy below 4/3. Two existing independent traversals also exhaust the entire second-prime-29 case directly, allowing 31 and all subsequent primes, with no integral completion. In the first, X remains free until a crossing of 4/3. The second bounds X before testing fixed exponents and covers a≤44 for this branch. Both also replay the case with all of 11,19,29 absent.

For each surviving second prime, when r primes remain after cofactor product M and divisor sum S, the next prime p must satisfy 3S(p+1)ʳ>4Mpʳ. Combining this condition with the residues and coprimality yields third-prime choices 29,31,43,47,61,67,73 after (7,19), and 19,31,37,61,67,73,79,103 after (7,11). The two traversals exclude every alternative to 29 in the first list and all third primes at least 67 in the second. The free traversal uses the ten-prime residue condition. The independent fixed-exponent replay searches a superset at its prefix steps. The transcript records the exponent caps, node counts and zero integral completions for each closed case.

Run from this directory with the parent certificate files present and assertions enabled.

    python -B -I with_seven.py

Codex prepared the computation for Pascal Wallisch. The listed prefixes remain under investigation.

## Additional fixed-exponent exclusions

The second-prime 19 case must begin **7,19,29,31**. After 7,19,29, the fourth-prime envelope admits 31,43,61,67,73,79. The free and fixed traversals close the four choices at least 61. For 43, the two-prime first-crossing bound from the nine-prime certificate gives a≤79. Both fixed traversals test every admissible exponent and return no ordered completion.

For the second-prime 11 case, 61 is also excluded as the third prime. The cap gives a≤94, and the two methods eliminate all 62 exponents surviving the gcd test. If the first three are 7,11,19, then 31 is impossible as the fourth. The cofactor prefix M=7·11·19·31 already has 3σ(M)−4M=2908>0, so deficiency of XM forces X≤21 and a=2. The two searches exclude every completion at that exponent. They also close every admissible fourth prime from 271 upward after 7,11,19. If instead the cofactor starts 7,11,31, the two traversals close all fourth primes at least 127.

The supplemental verifier uses the first-crossing exponent cap to select powers of 3, then runs the two existing independent prefix traversals. Each uses a separate terminal-pair algorithm. The product method tests the shorter sum or product residue progression, and can factor the exact hyperbola constant. The independent sum method tests a single sum progression or the larger divisors of the same constant. Both look for ordered integer completions, including composite terminal roots. Its fourth-prime checks for the higher branches use the original paired traversals.

    python -B with_seven_fixed.py

This supplemental command uses python-flint for terminal factorizations. The transcript is in with_seven_fixed.txt.
