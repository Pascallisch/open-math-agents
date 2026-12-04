# A control for conditions on every input prime

Team Nonexistence found an odd squarefree primitive abundant integer N with 35 prime bases and gcd(N,σ(N))=1. Every p+1 divides N+1 for p|N. Nevertheless N is semiperfect. There are 28 distinct proper divisors whose sum is the excess σ(N)−2N. Their complement among the proper divisors sums to N.

The integer and the 28 divisors are included as decimal literals in the checker. It confirms primality by trial division, the 35 local divisibilities, primitivity by removing the largest base and semiperfectness by checking each omitted divisor separately. The least common multiple of all p+1 equals 24,755,328. The full product of the blocks p+1 need not divide 2(N+1), even when every block separately divides N+1.

    python -BI check_lucas_control.py

The director independently checked the literal factors and divisor list. The control complements the proof team's construction of primitive abundant integers passing any one prescribed excess modulus. [Primitive abundance theorem](primitive-congruences.md) · [Executable certificate](check_lucas_control.py) · [Output](lucas-control-check.txt)
