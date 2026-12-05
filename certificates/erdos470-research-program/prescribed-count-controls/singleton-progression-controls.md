# Singleton progression controls from one deficient seed

All four examples use h=315=3²·5·7, for which σ(h)=624<630. Every fresh prime appears to exponent one and is 1 modulo 4. Each N is strictly primitive abundant, and each displayed sum is a representation of its actual excess by distinct proper divisors; complementing it proves semiperfectness.

| Fresh count | Fresh primes | N | Excess and certificate |
|---:|---|---:|---|
| 1 | 101 | 31815 | 18 = 3+15 |
| 2 | 157, 173 | 8555715 | 43578 = 3297+6055+7065+27161 |
| 3 | 257, 349, 353 | 9973413135 | 82530 = 35+11565+12355+15705+15885+26985 |
| 4 | 353, 389, 409, 577 | 10207842996015 | 8299170 = 8655+12355+18405+8259755 |

`singleton_progression_controls.py` proves all listed primes by trial division, computes each divisor sum from the full factorization, checks that the certificate terms are distinct proper divisors, and verifies that deletion of each prime occurrence gives a deficient integer. It prints every exact deletion excess. One-prime deletions suffice for strict primitivity because the divisor-sum index is nondecreasing under divisibility.

These four actual examples validate the requested definitions and consecutive fresh counts. They are semiperfect, not weird, and they do not by themselves prove the separate arbitrarily-large-count construction.
