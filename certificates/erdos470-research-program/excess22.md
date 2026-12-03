# When excess 22 certifies weirdness

Team Existence found that an odd N with σ(N)=2N+22 is weird if and only if none of **21, 57, 85, 117, 195** divides N. When 15 divides N the condition becomes avoidance of **7, 13, 17 and 19**. The director verified the arithmetic independently.

The proper divisors sum to N+22. Complementation among them exchanges a subset summing to N with a subset summing to 22. Only odd integers up to 21 can contribute to 22. All are proper whenever they divide such an N, since the odd integers up to 21 are deficient. A representation has an even number of distinct odd parts, and the least six already sum to 36. The pairs are (1,21), (3,19), (5,17), (7,15) and (9,13). The quadruples are (1,3,5,13), (1,3,7,11) and (1,5,7,9). Taking the least common multiple within each representation and deleting multiples of smaller entries gives the five divisors in the criterion.

Posca's constructive branch is N=3ᵃ5ᵇ11ᶜt, with a,b,c positive, t coprime to 165, and the four forbidden primes absent. Since σ(N)≡1 mod 3, both b and c must be even. The divisor 3⁴5²11² already has excess 8833; multiplying an integer of positive excess by d gives excess at least d times the original excess. Thus a≤3. At a=3 the divisor sum of 27 is divisible by 5, contrary to σ(N)=2N+22. Therefore a is 1 or 2. Team Existence takes the complementary 11-free family. An actual witness would still require solving the divisor-sum equation.

The director's verifier enumerates the partitions and checks the equivalence by a separate subset-sum calculation in all 192 possible divisibility patterns for small odd divisors. [Verifier](verify_excess22.py)

    python -BI verify_excess22.py
