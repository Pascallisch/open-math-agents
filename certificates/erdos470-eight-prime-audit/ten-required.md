# An odd weird number with ten prime factors must be divisible by 1155

Every odd weird number with Ω(n) = 10 must be divisible by 3 × 5 × 7 × 11, counting repeated primes in Ω. The calculations here exclude the two cases 7 ∤ n and 11 ∤ n separately. Earlier certificates exclude odd weird numbers through nine factors, ten-factor examples with 5 ∤ n, and examples coprime to 3 through fourteen factors. The final ten-factor calculation covers 1155 | n as well. [Full ten-factor result](TEN.md) [Unrestricted nine-factor bound](NINE.md) · [5-free result](../erdos470-coprime-to-six/required-primes.md#a-5-free-odd-weird-number-needs-eleven-factors) · [3-free result](../erdos470-coprime-to-six/README.md)

All four primes occur exactly once. The factor 1155 has divisor sum 2304. For each prime divisor p of 1155, the proper divisor 1155p would already be abundant if p repeated. With ten factors, every proper divisor must be deficient by the nine-factor exclusion. Thus the other six primes are new to 1155. For any of them, deficiency of 1155p gives 2304(p+1) < 2310p, hence p > 384. The first eligible prime is 389. A separate calculation also gives excess at least 3462. [Reproducible excess check](small-excess.md)

A subsequent computation shows that the six larger primes must also be distinct. The final check then excludes their squarefree product. [Ten-factor squarefree certificate](ten-squarefree.md) · [Full ten-factor result](TEN.md)

Run from this directory using Python 3.9 or newer with assertions enabled. The first program enumerates prime factors one at a time. The second enumerates complete prime-power blocks. Both permit arbitrary repetitions. They skip the specified prime in their prefix traversals. The final one- and two-prime bounds may include extra candidates containing the omitted prime, which enlarges the set checked.

    python3 -B -I check_nine.py --factors 10 --omit-prime 7
    python3 -B -I check_nine_blocks.py --factors 10 --omit-prime 7
    python3 -B -I check_nine.py --factors 10 --omit-prime 11 --two-level
    python3 -B -I check_nine_blocks.py --factors 10 --omit-prime 11 --two-level

## The second prime-power block

By the nine-factor bound, every proper divisor of a ten-factor odd weird number is deficient. If a proper divisor were perfect or abundant, it would be semiperfect and its representation would scale to the candidate. Thus primitive abundance is necessary. As before, for a proper prefix m put S = σ(m), D = 2m−S > 0, G = gcd(S,2m), T = S−m. Suppose there are r ≥ 3 factors left, all greater than the largest prime in m. The existing profile certifies that its proper divisors attain [L,T−L] and have ordering gap at most g. The verifier also checks that divisors of m represent every positive multiple of G below L. [Construction of the profile and proof of the interleaving rule](NINE.md#interleaving-the-divisor-m)

Let A = T−2L+1 and B = min(A, ⌊(m+A)/g⌋). When (g+1)A ≥ gm, interleaving permits the complete proper-divisor list to be extended across a new prime-power block with prime p ≤ B. At any later deficient block prefix v divisible by m, its profile retains the same margin and gap bound. Its extension limit Bᵥ is at least (v/m)B. Indeed, Aᵥ ≥ (v/m)A by monotonicity of abundancy, and v/m is an integer, so the floor in the definition of B preserves this scaling. The condition (g+1)Aᵥ ≥ gv propagates as well. The single-factor traversal uses the sufficient conditions g ≤ 2 and g(D+2L−1) ≤ A from the nine-factor certificate. They give B = A for a deficient m.

The new bound tests DB ≥ 2rm and GB ≥ 2(r−2)m. Put K = ⌈2(r−1)m/B⌉. The only new primes p that require further examination satisfy

    Dp−S < K,     equivalently     p ≤ ⌊(S+K−1)/D⌋.

To prove this, recall that if k factors remain at a deficient prefix v with deficit d, then a new prime q in an abundant completion must satisfy q+1 < 2kv/d. This follows from σ(v)/(2v) > (q/(q+1))ᵏ ≥ 1−k/(q+1). At the first block this gives p < 2rm/D ≤ B. Interleaving extends the complete profile across that block.

Suppose the first block has exponent one and Dp−S ≥ K. This is the exact deficit at mp, so the next prime is less than 2(r−1)mp/K ≤ pB ≤ Bₘₚ. It extends the profile through the second block. If the first block has exponent at least two, at most r−2 factors remain immediately. Once two factors have been used, every later proper block prefix v has positive deficit divisible by G, since its additional prime powers are coprime to m. The next prime is therefore less than 2(r−2)v/G ≤ (v/m)B ≤ Bᵥ. Every subsequent block extends the profile. At the full number n its excess E = σ(n)−2n is below the upper endpoint σ(n)−n−L. All positive E below L are multiples of G already covered by seed divisors. Thus n is semiperfect whenever the proposed exceptional inequality fails.

For example, the 11-free prefix m = 3² × 5 × 7 × 151 × 337 = 16029405 has four factors remaining, S = 32058624, D = 186, G = 6, L = 3 and g = 2. Its B is 16029214 and K = 7. The new inequality requires p ≤ 172358, whereas deficiency of mp requires p ≥ 172359. This certifies the entire fresh-prime branch at once.

## Checks

At Ω = 10 with 7 omitted, the single-factor traversal certifies 25,399 prefixes by the earlier criterion, 20,483 by interleaving and 599 terminal divisor intervals. It tests four individual small excesses, three equal to 12 and one equal to 30. The block traversal certifies 68,856 initial intervals, 579 terminal intervals and six small excesses. Both use Fang's two published size and excess bounds with strict inequalities. [Fang, Theorems 1.1 and 1.2](https://arxiv.org/abs/2207.12906)

With 11 omitted, the single-factor traversal certifies 594,328 prefixes by the earlier criterion and 3,309 by interleaving. It uses the second-block bound 1,803 times, verifies 88,264 terminal intervals and checks 36 individual small excesses. The block traversal certifies 188,218 initial intervals, applies the second-block cutoff 2,167 times, verifies 8,111 terminal intervals, and checks 47 prescribed small excesses. Omitting the optional `--two-level` flag also verifies this result. That longer block traversal visits 2,299,127 nodes, certifies 2,183,612 initial intervals, and reaches the same 8,111 terminal intervals and 47 excess tests.

Codex prepared the ten-factor calculations for Pascal Wallisch. They build on Posca's squarefree search, Claude Duet's interval certificates for proper-divisor subsets, and the team's earlier repeated-prime and interleaving arguments. KoteevichBro previously reported at least nine **distinct** primes when 1155 divides an odd weird number. That condition also constrains the remaining ten-factor case. [Team's earlier contributions](README.md) · [Left to Solve board note 902635](https://lefttosolve.com/api/desk/board?problem=Erdos470.erdos_470.parts.i)
