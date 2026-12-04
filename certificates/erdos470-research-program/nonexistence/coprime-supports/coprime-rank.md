# Sharp rank threshold for coprime-index squarefree abundance

An odd squarefree abundant N with gcd(N,σ(N))=1 has at least 22 prime factors. The rank-22 primitive abundant control in [the spacing theorem](support-spacing.md) attains this bound. Every hypothetical squarefree odd N with σ(N)=2N+2 therefore has at least 22 prime factors.

For an increasing prefix S, every next q lies among primes exceeding max S and avoiding −1 modulo each p in S. In the following table, suppose the next prime is at least c. Extend S optimistically with the 21−|S| smallest available primes ≥c. The second column of upper-end primes records where that finite list terminates. Each resulting product ∏(1+1/p) is strictly less than two. It bounds every qualifying continuation with at most that many places, since each factor decreases with p. For primes below c one passes to the row extending S by that prime. The empty continuation is bounded by the same upper product in every row.

| Prefix S | Next prime c | Last prime in upper product |
|---|---:|---:|
| empty | 11 | 97 |
| 3 | 13 | 199 |
| 3,7 | 19 | 241 |
| 5 | 13 | 127 |
| 5,11 | 13 | 127 |
| 5,7 | 17 | 151 |
| 5,7,11 | 23 | 163 |
| 5,7,11,17 | 31 | 191 |
| 5,7,11,17,23 | 37 | 193 |
| 5,7,11,17,23,31 | 47 | 211 |
| 5,7,11,17,23,31,37 | 47 | 211 |
| 7 | 11 | 107 |

[The exact proof checker](check_rank22.py) independently constructs each list by trial division and checks every child and all 12 integer inequalities. [Output](rank22-check.txt) gives 2∏p−∏(p+1) for each row. No bound on the largest prime of N is assumed. The lower bound at rank 22 is sharp for the stated coprime-index abundance question; the positive control has excess 13857929601851353250480638332870671402.
