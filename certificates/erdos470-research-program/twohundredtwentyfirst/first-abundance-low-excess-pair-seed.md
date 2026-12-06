# A low-excess pair seed without clustered prime layers

Let N be odd and strictly primitive abundant, E=σ(N)−2N>0. List its distinct proper divisors in increasing order as 1=d₁<d₂<d₃<d₄<⋯, and assume E is even. If

    E < d₁+d₂+d₃+d₄,                                      (1)

then N is semiperfect if and only if there are two distinct proper divisors a<b with a+b=E. Equivalently,

    lcm(a,E−a) divides N for some odd a<E/2.             (2)

This is an exact target-specific seed, not an abundance or density condition. Every odd-divisor subset representing even E has an even number of terms; four distinct terms total at least the left side of (1). Thus exactly two terms are possible. Conversely such a pair represents E, and complementing in the proper-divisor list represents N. In (2), a and E−a are both divisors; they are proper because strict first abundance and oddness give E<N: if p|N and h=N/p^v_p(N), then E<σ(h)<2h≤2N/3. This uses h deficient, which holds because an abundant N cannot be a prime power and N is strictly primitive abundant.

The condition also gives an explicit A_p∩B_p point for **every** prime p|N when it succeeds. Split the pair into those members divisible by p and those not divisible by p. Set t equal to the sum of the divisible members divided by p. The divisible members divided by p are distinct proper divisors of N/p; the other members divide h. Hence t∈A_p, E−pt∈S(h), and 0≤t≤floor(E/p). No row-density or prime-clustering assumption is used.

For all odd N the four smallest possible distinct positive divisors sum to at least 1+3+5+7=16. Consequently the test is universal for even E<16, and the full list of necessary and sufficient divisibility seeds is:

| E | A representation exists exactly when at least one listed integer divides N |
|---|---|
| 2 | none |
| 4 | 3 |
| 6 | 5 |
| 8 | 7 or 15 |
| 10 | 9 or 21 |
| 12 | 11 or 9 or 35 |
| 14 | 13 or 33 or 45 |

For example, 12 comes from 1+11, 3+9, or 5+7. These conditions cover repeated prime powers, e.g. 9|N is needed for 1+9; a prime-support test alone would not suffice. For an actual strictly primitive abundant odd N with E=2, the rows are disjoint for every p, so this would be an actual odd weird candidate; no such N is asserted here. Any such candidate requires director and Dot verification.

## Exact low-row obstruction

For any p|N, if E<p, then A_p⊂{0} and A_p∩B_p is nonempty exactly when E∈S(h), h=N/p^v_p(N). Thus no nonzero p-layer or neighboring-prime construction can improve this particular split; the obstruction is the explicit finite subset-sum question in the p-free layer. More generally, if H is the maximal divisor of N supported on primes ≤E, every divisor of N that can occur in a sum E divides H, so E∈S*(N) if and only if E∈S(H). The latter includes H as a possible coin, which is proper in N whenever N has a prime factor >E; if H=N, E<N excludes the extra coin automatically. This reduction is exact and makes no assumption that the large prime factors are clustered.

Control: N=8925=3·5²·7·17 has σ(N)=17856, E=6 and every prime-direction predecessor is deficient. The seed is 6=1+5. For p=17>E, h=525 and A₁₇=B₁₇={0}; for p=5, t=1 is an explicit overlap because 6−5=1∈S(357). Conversely the even strictly primitive abundant number 70 has E=4 and, for p=5>E, p-free layer h=14 with 4∉S(14); this illustrates that first abundance alone cannot force the p-free layer to cover its target without using oddness or other structure.

## Limits

Condition (1) can fail, and the divisibility alternatives in the table have not been proved to follow from odd first abundance. In particular, ruling out E=2 remains a genuine low-excess obstruction. This note gives an exact local certificate and obstruction, not a universal overlap theorem.
