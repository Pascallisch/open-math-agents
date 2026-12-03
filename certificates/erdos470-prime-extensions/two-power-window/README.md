# Exact divisor-sum gaps for two powers, and what they imply for odd weird numbers

Let M=3ᵃ7ᵇ with a≥4 and b≥2. Write σ for the sum of all positive divisors and T=σ(M)−M for the sum of the proper divisors of M. Put

    F = {2,5,6,14,15,18,23,26,42,45,54,126,135}.

**The sums of distinct proper divisors of M are exactly [0,T] with F and T−F removed.** Here T−F means the thirteen numbers T−f for f in F.

This gives an exact test at low excess for every odd N=Mt with gcd(t,21)=1. The other primes and their exponents are unrestricted. A second consequence applies at every positive excess. For example, if 42 divides a+1 and 3 divides b+1, an odd weird N needs at least **37 more distinct primes** besides 3 and 7. [All-excess proof and further cases](rank.md)

## Proof of the subset-sum formula

At (a,b)=(4,2) the fourteen proper divisors are 1,3,7,9,21,27,49,63,81,147,189,441,567,1323, with total 2,928. Starting with the single sum zero, a divisor d replaces the set A by A∪(A+d). After all fourteen steps the absent values are precisely F and 2928−F. The Python checks use an integer bitset and direct subset enumeration. Lean evaluates the complete bitset identity in the kernel. In the same ordering the largest difference between a divisor and the sum of earlier divisors is 3.

If an ordered list with total S represents all of [136,S−136], adjoining a weight d≤S−271 extends coverage through S+d−136. The original interval and its translate by d overlap or touch at consecutive integers. By multiplicativity, T/M increases in each exponent and at the corner equals 2928/3969. Since M≥3969, this gives T−271≥2M/3.

When the exponent of 3 increases by one, keep the old proper divisors. The new ones are the former M and 3ᵃ⁺¹7ʲ for 0≤j<b. Each of the latter is at most 3M/7, so add them first. Once their largest is included the available width is at least 2M/3+3M/7≥M, and M can be added.

When the exponent of 7 increases by one, the new divisors are the former M and 7ᵇ⁺¹3ⁱ for 0≤i<a. First add the terms up to and including 7M/27. Then add 7M/9, M and 7M/3 in that order. The width before these last three additions is at least 2M/3+7M/27, then at least 2M/3+7M/27+7M/9, then at least that amount plus M. Each is sufficient. The condition a≥4 ensures that all three indicated powers of 3 occur.

Both extensions preserve the margin 136 and an ordering with largest difference at most 3. All new divisors exceed 135, so the low missing values stay exactly F. Reflection about half the total gives exactly their complements at the high end. Induction proves the formula at every exponent pair.

## Exact test for an abundant multiple

Write E=σ(N)−2N. Representing E by distinct proper divisors is equivalent, by complementation, to representing N. Suppose 0<E≤T. The number M is deficient, so E<M. If E is outside F and T−F, the proper divisors of M already represent it.

For E in F, N is weird **if and only if every prime p dividing t with p≤E is in the indicated row**. Primes above E have no effect on this test.

| E | Allowed primes p≤E |
|---:|---|
| 2, 5, 6, 14 | none |
| 15, 18 | 13 |
| 23 | 17 |
| 26 | 11 |
| 42 | 19, 37 |
| 45 | 19, 31, 43 |
| 54 | 31 |
| 126 | 103 |
| 135 | 109 |

If E−p is attainable using the seed, adding p represents E. This leaves only the primes with E−p in F. At E=23 the additional possibility p=5 is excluded by 23=3·5+7+1. For each surviving p, 3p>E, and the sum of any two distinct surviving primes in one row exceeds E. Thus a divisor involving a new prime could contribute only that prime on its own. This proves sufficiency, including repeated prime factors of t.

For E=T−z with z in F, N is weird **if and only if every prime p dividing t with p≤E has E−p in F**. To see this, the single divisor p gives a representation unless E−p is a missing seed sum. The two alternatives are E−p in F and z+p in F. In the latter case choose the least power c of 3 with z+cp>135. Since p≥5 and z+p≤135, we have c≤81 and 136≤z+cp≤405. Thus E−cp=T−(z+cp) lies in the seed's central interval, and cp supplies the remaining divisor. Conversely every surviving p is at least E−135>E/2. As in the low rows, no multiple of p can contribute and two different surviving primes cannot both be used.

## Size of a candidate at reflected excess

Every weird example at E=T−z needs at least **753 distinct primes in t**, even if they can occur to arbitrary powers. More generally, if k is their number, then 8k>E−135. Indeed each p is at least P=E−135, and σ(M)/M<7/4. If k≤P/8, the product of (1−1/p) is at least 1−k/P≥7/8. Even the limiting index obtained from p/(p−1) would then fail to reach two.

Away from (4,2), T≥8841, so the last inequality forces k≥1072. At (4,2) the seed index is 6897/3969 and gcd(M,σ(M))=3 forces 3 to divide z. For each z, take the smallest prime bases allowed by the exact reflected test, multiplying their limiting index factors until the product with 6897/3969 exceeds two. This bounds all smaller selections because p/(p−1) decreases with p. Ordered by z=6,15,18,42,45,54,126,135, the lower bounds are 794,791,791,784,782,779,760,753. Both checkers use exact integer arithmetic.

## Verification

    python -BI check.py
    python -BI independent.py
    lean -DwarningAsError=true DivisorWindow.lean

The two Python programs use the standard library. The independent interval checker also reconstructs the full missing set directly at 169 exponent pairs. Lean 4.33.1 with Std checks the base bitset and the interval and rank arithmetic lemmas. The number-theoretic induction and prime arguments are given above and in the companion proof. Codex derived and checked these results for Pascal Wallisch, building on the team's earlier work on subset-sum intervals. [Transcripts](results.txt)
