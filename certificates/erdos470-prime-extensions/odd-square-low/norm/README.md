# Quadratic residues force prime factors and exponents at odd excess

Write E=σ(N)−2N. An odd N with odd E is a square, say N=x². If an odd prime r divides σ(N) and r does not divide 2E, then −2E must be a nonzero square modulo r, since (2x)²≡−2E modulo r. This applies to every divisor of each factor σ(pᵉ) of σ(N). In particular, when 3 divides e+1 it applies to the prime divisors of p²+p+1.

Two consequences are an unrestricted restriction on the exponent of 7, and a lower bound of **1,221,669 distinct cofactor primes** for the specified excess-135 family with squared cofactor primes.

## An exponent restriction with no bound on N or on the number of primes

Suppose E=15s², where all prime divisors of s belong to {3,5,7}. If 7 divides N, write b for its exponent. **Every prime divisor of b+1 is 1 or 11 modulo 12.** This holds for every odd integer with such an excess, including E=15 and 135.

Indeed b is even. If 3 divides b+1, then 19 divides 1+7+7²=57 and hence divides σ(N). But −30 is a quadratic nonresidue modulo 19, and 19 does not divide s. This excludes 3. For an odd prime ℓ other than 3 dividing b+1, let S=1+7+⋯+7^(ℓ−1). It divides σ(N) and is coprime to 2, 3, 5 and 7. For 5 this uses the order four of 7 modulo 5. Every prime divisor r of S must consequently satisfy (−30/r)=1. Multiplying gives the Jacobi symbol (−30/S)=1.

Modulo 120, the pair (7ᵈ,1+7+⋯+7^(d−1)) repeats after 12 steps since 7¹²≡1 and its geometric sum is zero. For d≡1,5,7,11 modulo 12 the sum is respectively 1,41,97,17 modulo 120. Quadratic reciprocity gives signs +1,−1,−1,+1. The two negative signs prove the assertion. In particular b≥10 when 7 occurs.

The same reasoning at E=5s² with the same allowed prime divisors of s shows that **every prime divisor of b+1 other than 3 is 1 modulo 4**. In this case the symbol is (−10/S), of period 40 in its odd denominator. The geometric sum repeats modulo 40 after four steps. The signs for d=1,3 modulo 4 are +1,−1. The exception at ℓ=3 accounts for a possible common factor of S and E.

## When all cofactor primes are squared

Now take N=3ᵃ7ᵇt with a≥4, b≥2, gcd(t,21)=1, and suppose N is weird. Take t to be a product of k distinct prime squares. At the five odd excesses under 136, the seed's missing sums restrict the possible primes at or below E, and the 3-adic valuation fixes the number of cofactor primes that are 1 modulo 3. Write j=v₃(b+1). The other cofactor primes are 5 modulo 6. The restrictions above give j=0 at E=15 and 135. [Seed and valuation proofs](../README.md)

| E | j | Lower bound on k |
|---:|---:|---:|
| 5 | 0 | 1,976 |
| 15 | 0 | 5 |
| 23 | 0 | 63 |
| 45 | 0 | 9 |
| 45 | 1 | 25 |
| 45 | 2 | 1,976 |
| 135 | 0 | **1,221,669** |

For a candidate prime p of t, every prime factor r of p²+p+1 other than 3 must split for the indicated quadratic character and must differ from 7. Indeed 7 divides N and is coprime to each of the five excesses. A prime divisor of p²+p+1 other than 3 is 1 modulo 3, so neither 5 nor 23 can occur. After setting aside 3, the characters for the five excesses are respectively −10, −30, −46, −10 and −30. The factor of 3 is accounted for exactly by the valuation budget. The index of p² is 1+1/p+1/p². The largest possible product at fixed counts in the two modulo-3 classes uses the smallest surviving primes in each class. For abundance this product times 7/4 must exceed 2, since the actual seed index is strictly less than 7/4.

At E=135 there are three places for primes 1 modulo 3. The smallest three passing the individual tests are 199, 211 and 241. They maximize the upper bound, and other triples are also covered. Including all 412,563 surviving ordinary primes up to 100,000,000 gives a product, including the seed upper bound, below 1.984261. For any fixed larger count, the largest possible product uses all of those ordinary primes first. Let B=99,999,995, the largest integer at or below the cutoff that is 5 modulo 6. The ith further ordinary prime is at least B+6i. For z>6, Bernoulli's inequality gives (z/(z−1))⁶ < z/(z−6). The product of the next L prime indices, raised to the sixth power, is therefore bounded by (B+6L)/B. With L=809,102, the combined upper bound is still below 2. The exact integer checks give k≥412,566+809,102+1. This argument includes primes of arbitrarily large size.

Two programs classified all prime bases through 100,000,000. The C++ program divides each p²+p+1 by all prime factors up to the cutoff plus one, using its two roots modulo each prime r≡1 modulo 3. Any remaining cofactor is prime since (p²+p+1)<(100,000,001)². It tests that cofactor with a Legendre symbol. The Python program strikes residue classes only at forbidden small primes, then tests the Jacobi symbol of the whole polynomial value with its factor of 3 removed. A forbidden large prime can occur only once and would give sign −1. The two complete classification files agree byte for byte. A third calculation uses trial division through p=20,000, verifies small crossing products by exact integers and verifies the large-rank bound with products in blocks of 256 and outward rounding.

## Four borderline ranks

The plain product test leaves k=4 at E=15, k=62 at E=23 and k=8,24 for j=0,1 at E=45. We ruled out these four ranks for every seed exponent. If the class of the variable prime is fixed, let R=u/v be the maximal limiting seed index times the product of the remaining k−1 squared-prime indices. Here R<2 in each case. The variable prime q must satisfy q≤⌊(2v−1)/(2v−u)⌋. Both support orders recovered respectively 2, 3, 399 and 46 supports.

For a support set write t for its product of squares, U=σ(t), X=3ᵃ and Y=7ᵇ. The exact equation is

    AXY − BX − CY + F = 0
    A = 21U − 24t, B = 3U, C = 7U, F = U − 12E.

The surviving supports have A>0, and BC−AF=24tU+12EA>0. At a solution necessarily AX>C and AY>B. These inequalities also follow by dropping the finite deficit of one seed factor from its index while retaining the other. The function X=(CY−F)/(AY−B) then decreases with Y. The smallest possible even power of 7 satisfying AY>B gives a finite upper bound on X. One search enumerates the even powers of 3 up to that bound and checks Y exactly. The other bounds Y by the least even power of 3 with AX>C and checks X independently. Both recover the actual excess of 99,225 as a positive control and find zero solutions in the four displayed borderline ranks.

## Reproduction

Use Python 3.9+ and a 64-bit system with C++17 and GMP. The full prime classifications require local temporary space. Each command runs from this directory.

    g++ -std=c++17 -O3 -Wall -Wextra -Werror factor_sieve.cpp -lgmpxx -lgmp -o factor_sieve
    ./factor_sieve 100000000 > factors.tsv
    python -BI jacobi_sieve.py 100000000 > characters.tsv
    cmp factors.tsv characters.tsv
    python -BI rank.py factors.tsv 100000000 > ranks.jsonl
    python -BI verify.py characters.tsv 100000000 ranks.jsonl
    python -BI border.py factors.tsv forward
    python -BI border.py characters.tsv backward

Codex derived and checked these consequences for Pascal Wallisch, building on the team's low-excess missing-sum theorem. The existence of an odd weird number remains open. [Recorded output and hashes](results.txt)
