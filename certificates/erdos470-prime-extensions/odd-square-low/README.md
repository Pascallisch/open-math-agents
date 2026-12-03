# Odd low excess, prime counts and higher exponents

Let N=3ᵃ7ᵇt be odd with a≥4, b≥2 and gcd(t,21)=1. Write E=σ(N)−2N and k for the number of distinct primes of t. If N is weird and 0<E<136 is odd, then E is one of **5, 15, 23, 45, 135** and N is a square. This note derives restrictions on the prime powers of t for every size of N. **At excess 135, at least 26 distinct primes besides 3 and 7 are necessary even with unrestricted exponents.** A separate computation checks every exponent choice at the only remaining borderline rank. [Exact low-gap criterion](../two-power-window/README.md)

## Valuations and parity

For odd N, σ(N) is odd exactly when all prime exponents are even. The seed-gap criterion restricts the primes p≤E in t to the following lists, in order of the five excesses: none, {13}, {17}, {19,31,43}, {109}. In particular 5 never occurs. Each of the five excesses is coprime to 7. Because 7 divides N, it cannot divide σ(N). If p≡2 or 4 modulo 7 then p has order three modulo 7. Such a p cannot occur to exponent e with 3 dividing e+1. In particular, **109 cannot occur just squared** at excess 135.

Let j=v₃(b+1). Since a>v₃(E), the exact 3-adic valuation of σ(N)=2N+E is v₃(E). A prime p≡2 modulo 3 to an even exponent contributes no factor of 3. For p≡1 modulo 3, v₃(σ(pᵉ))=v₃(e+1). Indeed write e+1=3ʷu with 3 not dividing u. Summing the first u powers contributes u modulo 3. Each subsequent factor 1+y+y² with y≡1 modulo 3 is 3 modulo 9. The block at 3 contributes 1 modulo 3. Thus

    j + Σ v₃(eₚ+1) = v₃(E),

where the sum ranges over the cofactor primes p≡1 modulo 3. If E=5 or 23, no term contributes a factor of 3. The number of primes congruent to 1 modulo 3, including 7, whose exponent is 4 modulo 6 must then be odd because σ(N)≡E≡2 modulo 3. If the cofactor is a product of distinct prime squares, this forces b≡4 modulo 6.

Modulo 4, a factor p≡3 to even exponent e contributes 1. A factor p≡1 to even exponent e contributes (−1)ᵉᐟ². Thus the number of cofactor primes congruent to 1 modulo 4 with exponent 2 modulo 4 is odd for E=5,45 and even for E=15,23,135. [Finite residue checks in Lean](OddSquare.lean)

## If every cofactor prime occurs exactly twice

In this case exactly v₃(E)−j cofactor primes are 1 modulo 3, and no cofactor prime is 2 or 4 modulo 7. For each fixed count and parity class, the highest possible product of prime indices is achieved by taking the smallest allowed primes, since I(p²)=1+1/p+1/p² decreases with p. A candidate needs their product to exceed 8/7 because I(3ᵃ7ᵇ)<7/4. Here are lower bounds on k. A blank entry means that j is impossible.

| E | j=0 | j=1 | j=2 | j=3 |
|---:|---:|---:|---:|---:|
| 5 | 4 | | | |
| 15 | 2 | 4 | | |
| 23 | 4 | | | |
| 45 | 5 | 7 | 15 | |
| 135 | 62 | 69 | 78 | 90 |

One enumeration tries the possible counts in the four classes determined by residues modulo 3 and 4. The independent method takes the smallest primes in each of the two modulo-3 groups. To change a parity, the best available exchange replaces the largest selected prime of one parity class by the smallest unselected prime of the other. Any alternative of changed parity includes such an exchange, and each additional exchange from the unconstrained initial selection only decreases the product. Checking both eligible groups gives the exact parity-constrained maximum.

## Allowing larger powers at excess 135

Let u be an upper bound on the number of primes in t whose exponent is at least four. Allow their index to reach its limiting value p/(p−1) for an upper bound. Allow their 3-adic cost to be zero as well. Of the primes occurring just squared, at most 3−j may be 1 modulo 3. The count of the others is unrestricted, and their bases must still avoid 2 and 4 modulo 7. These relaxations yield the following necessary lower bounds on k.

| j | u=0 | u=1 | u=2 | u=3 | u=5 | u=10 |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 62 | 52 | 46 | 42 | 34 | 26 |
| 1 | 69 | 58 | 51 | 45 | 37 | 27 |
| 2 | 78 | 65 | 57 | 50 | 41 | 29 |
| 3 | 90 | 74 | 65 | 57 | 45 | 30 |

Classify each permissible prime as an ordinary square base, a square base costing one factor of 3, or a base forbidden to a square. Both index bounds decrease with p within each class. The ratio of the limiting prime index to its square index is p³/(p³−1), also decreasing. For any fixed allocation of higher exponents and squares among the classes, the largest product therefore uses the smallest bases in each class and assigns the higher-exponent slots first. Comparing these rational products with 8/7 gives the table. No optimum using k primes needs more than the first k primes of any class. The independent calculation instead processes these primes one by one and tracks the largest rational product at each permitted count of primes, higher exponents and factors of 3.

Even allowing every exponent to be arbitrarily large, the product of the first 24 limiting prime indices is insufficient. The possible primes are 109 and the primes above 135. The resulting elementary lower bound is k≥25. At k=25 the tradeoffs would require eleven or more cofactor primes to occur to the fourth power or higher. Exhausting all 10,880 feasible supports eliminates k=25 entirely, giving k≥26 at every exponent choice. [Full borderline calculation](rank25/README.md)

Run the three Python 3.9+ standard-library programs with assertions enabled. Lean 4.33.1 with Std checks the displayed small-prime residue predicates.

    python -BI bounds.py
    python -BI trade.py
    python -BI independent.py
    lean -DwarningAsError=true OddSquare.lean

Codex derived and checked the restrictions for Pascal Wallisch using the team's exact low-gap criterion. [Outputs](results.txt)
