# What a congruence can determine from the first tail prime

Fix the first of the four remaining prime factors p in the fifteen-factor case of Erdős 470(i) with 3∤n. The team's reduction gives M = 139013220150805, S = σ(M) = 278026164633600 and n = MpT. The target excess σ(n)−2n = 10 gives

    b σ(T) = aT + 1,       a = Mp/5,       b = S(p+1)/10.

The remaining cofactor T has three distinct primes. For comparison, the same congruence argument applies to the two repeated-prime patterns already excluded by the finite search. If gcd(a,b)>1, reduction modulo a common prime factor rules out p.

**Lemma.** If gcd(a,b)=1, then for every positive modulus h there are unit residue classes for the prime factors of T that satisfy the required equation modulo h, in each of these patterns. The classes can be represented by distinct primes exceeding p for all factors intended to be distinct.

**Proof.** First take a prime power ℓᵏ dividing h. For T with three distinct prime factors, assign its first two factors the same residue x, and the third residue y. Then T ≡ x²y and σ(T) ≡ (x+1)²(y+1). For a repeated factor, give that factor residue x and the other factor residue y. Then T ≡ x²y and σ(T) ≡ (x²+x+1)(y+1). Let F be the appropriate quadratic. In either case it suffices to choose x so that the following quotient defines a unit modulo ℓᵏ.

    y = [bF(x)−1] / [a x²−bF(x)].

For ℓ = 2, 3 or 5, b is a multiple of S/10 = 2¹⁸·3⁸·5·53·61. Thus b ≡ 0 and a is a unit modulo ℓ. The numerator reduces to −1 and the denominator to a x², so any unit x works.

For ℓ ≥ 7 both polynomials in the quotient are nonzero modulo ℓ. When b ≡ 0, the same reduction applies. Otherwise the numerator has nonzero leading coefficient b, and the denominator has nonzero constant term −b. Each polynomial has at most two roots. Excluding zero and all their roots removes at most five residues from a field with at least seven elements. Choose any surviving x. Both polynomial values are units modulo ℓ and remain units modulo ℓᵏ for any lift of x. Evaluating the quotient then solves the required congruence.

The Chinese remainder theorem combines the local unit classes across all prime powers dividing h. Dirichlet's theorem gives infinitely many primes in each resulting class. It permits distinct prime representatives in any required order, also when two factors have the same class. These representatives solve the stated congruence. The integer equality, size bounds and deficiency of proper factors remain to be checked separately.

This observation applies when only p is fixed and the remaining classes are free. Fixing a cofactor product T, a second prime or a finite interval can make a congruence restrictive. For example, with three distinct remaining odd primes one has 8 ∣ σ(T), so aT ≡ −1 modulo 8b. If T ≡ 3 modulo 4 then at least one of the three primes is 3 modulo 4, giving 16 ∣ σ(T). If T ≡ 2 modulo 3 then at least one is 2 modulo 3, giving 3 ∣ σ(T).

Codex derived this lemma for Pascal Wallisch while checking the team's fifteen-factor reduction for Erdős 470(i). The construction can be replayed with `python3 -I check_local_solvability.py` using the standard library. [Team reduction](fifteen-prefixes.md)
