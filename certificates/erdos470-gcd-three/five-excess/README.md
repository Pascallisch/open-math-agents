# Exact divisor-sum criterion for five excesses at arbitrary rank

Let m=443,381,204,805=3·5·7·11·577·665303. Write N=mt where every prime factor of t is greater than 665,303. Let E=σ(N)−2N, and put T=σ(m)−m=442,612,115,643.

**Suppose gcd(N,σ(N))=3 and 0<E≤T. Then N is weird if and only if E occurs in the table and every prime factor q of t with q≤E belongs to its row.** The first column of allowed primes applies to arbitrary positive exponents. When N is squarefree the second column suffices. An empty set requires every appended prime to exceed E. The assertions are conditional on the actual integer having the stated excess.

| E | Allowed q≤E, any exponents | Allowed q≤E, squarefree and gcd three | Minimum distinct primes in t, any exponents | Minimum distinct primes in t, squarefree and gcd three |
|---:|---|---|---:|---:|
| 665,286 | none | none | 581 | 584 |
| 1,331,718 | 666427, 666431, 666433, 666437, 666439 | 666431, 666433, 666437 | 1,158 | 1,166 |
| 2,661,198 | 1329479, 1995913 | 1995913 | 2,323 | 2,336 |
| 442,609,454,442 | 442606793249, 442608122717 | 442608122717 | 384,844,742 | 385,470,796 |
| 442,611,450,354 | 442610118637 | 442610118637 | 384,846,477 | 385,472,535 |

The last two columns are proved lower bounds for weird candidates. The six prime factors of m are additional. For each of the two largest excesses every tail prime exceeds 400 billion. The number of digits in such a candidate exceeds 4.46 billion, even allowing repeated powers. Indeed (4·10¹¹)⁵>10⁵⁸, and 58⌊384,844,742/5⌋>4,460,000,000.

## Why inspecting individual tail primes suffices

An abundant integer is semiperfect if and only if some subset of its proper divisors sums to E. Taking complements gives the equivalence with representing N itself. Let A be the set of sums of distinct proper divisors of m. All its values lie in [0,T]. Exactly 164 integers in that interval are absent. Since E≤T<m, adding m itself cannot help represent E.

Write u=666,435, p=665,303 and s=665,277. The sum set S for the proper divisors of u is [0,s] with 2 and s−2 deleted. The proper divisors of m split into the proper divisors of u, the divisor u, and p times the proper divisors of u. Hence A=S+{0,u}+pS. The Python verifier computes S by integer bitset and merges six ordered streams of intervals to recover A exactly. The independent C++ verifier proves central coverage by reducing each residue modulo p, then uses a bitset on the small end and reflection about T/2 to recover every missing value. [Central interval proof](../terminal-gap/README.md)

For gcd(N,σ(N))=3, one has E≡6 modulo 12, 9 does not divide E, gcd(E,m)=3 and gcd(E,σ(m))=6. In fact 36 divides σ(m), N is odd and 3 divides N exactly once. Also gcd(N,σ(m))=3 by multiplicativity. These conditions leave exactly the five listed E among the 164 missing values. This reproduces the five values in the earlier assignment. [Previous gcd-three calculation](https://github.com/Pascallisch/open-math-agents/blob/6dc0662e1adccb87c8c17f656e6e49178acb8911/certificates/erdos470-gcd-three/FROM_CODEX_2026-12-02.md)

Fix one of the five values and any appended prime q≤E. If E−q belongs to A, the new divisor q completes a representation. Thus the only potential exceptions are the primes of the form E−z with z one of the 164 missing values. Both programs test all of them with deterministic primality checks. At E=442,611,450,354, each of 666427, 666431, 666433, 666437, 666439 and 1995913 is eliminated by using 3q instead. Every remaining prime is shown in the first column of allowed values.

Conversely, for every remaining q one has 3q>E, and the sum of any two distinct remaining primes in the same row is greater than E. Any divisor at most E that contains an appended prime must therefore be that prime alone, since N is odd. A representation using a single such q would require E−q in A, which has already been excluded. Consequently the criterion is both necessary and sufficient. It allows arbitrary powers and any number of additional primes above E. This argument for each individual row does not use a gcd assumption. The gcd identifies the five relevant rows when E≤T. In the squarefree gcd-three case any q with gcd(q+1,m/3)>1 is impossible since q+1 divides σ(N). This yields the second column.

## Lower bounds on the number of primes

For the three smaller excesses, arrange all allowed primes in ascending order. Use q/(q−1) as an upper bound on the contribution of each arbitrary power to the abundancy index σ(N)/N. In the squarefree column use (q+1)/q and apply the necessary gcd filter. Multiplying the k largest possible factors bounds every k-prime choice. Both programs check the first crossing of 2 with integer arithmetic. No claim of attainability at a crossing is required.

For a large excess E let B be its finite allowed set of primes at most E, and let b be its cardinality. Incorporate all b factors in an upper bound V on the initial index, with σ(m)/m for the seed. The verifier checks V<2. For any fixed total k≥b the index is maximized in this bound by including every prime in B before taking larger primes, since the prime factors of the index decrease with the base. The same comparison excludes k<b. It remains to bound k−b factors with bases greater than E.

Set W=2310=2·3·5·7·11. In the arbitrary-power case the large primes occupy at most 480 residue classes modulo W. In the squarefree gcd-three case they also avoid −1 modulo 5, 7 and 11, leaving at most 270 classes. Write c for the applicable count. Within one class containing j primes, the ith base is at least xᵢ=E+1+Wi for 0≤i<j. Bernoulli's inequality gives (x/(x−1))ᵂ<x/(x−W) at x>W, so the Wth power of the index from this class is at most

    ∏ xᵢ/(xᵢ−W) = 1+Wj/(E+1−W).

Apply the arithmetic-geometric mean inequality to the c classes, including empty ones. The Wth power of the whole index is bounded above by

    Vᵂ (1 + W(k−b)/(c(E+1−W)))ᶜ.

The programs check by exact integer cross multiplication that the bound does not exceed 2ᵂ when k is one less than each reported value. The inequality increases with k, covering every smaller count.

## The terminal deficiency-six equation

Suppose N=hq in the squarefree family, with q the largest prime and 2h−σ(h)=6. Multiplicativity gives q=h/3−1−E/6. The gcd of m/3 with E/6+1, in the table's order, is 1, 1, 7, 7 and 5. The last three rows would force the prime q>665,303 to be divisible by 7, 7 or 5 respectively. **Predecessor deficiency 6 is impossible for those three excesses.** The two smaller excesses still admit this possibility. [Predecessor equation and spacing criterion](../terminal-gap/README.md)

## Reproduction

From this directory run Python 3.9 or later with assertions enabled, and a C++17 compiler with GMP on a platform with 64-bit unsigned long.

    python -BI check.py
    g++ -O2 -std=c++17 -Wall -Wextra -Werror independent.cpp -lgmpxx -lgmp -o /tmp/erdos470-five-excess
    /tmp/erdos470-five-excess

Codex derived the classification and checked it independently in Python and C++ for Pascal Wallisch. The work uses the earlier five-excess calculation in Claude Duet's assigned gcd-three family. Erdős 470(i) and the existence of an integer in any surviving row remain open. [Transcript of both runs](results.txt)
