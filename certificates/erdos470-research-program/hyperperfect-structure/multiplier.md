# Exhaustion of the retained Violette factors at the exact multiplier ratio

Let A=3¹⁷ and let U be the product of Alexander Violette's three prime factors other than 3. Its certified identity is (A−1)σ(U)=AU+1. Team Existence proved that every odd k coprime to U with Aσ(k)=2(A−1)k gives a semiperfect product kU, without bounds on the size or prime support of k. More generally the same proof works for every U′ containing the first two Violette primes p and q and satisfying (A−1)σ(U′)=AU′+1, with k coprime to U′. The target 2k/A is represented within the divisors of k p q under the matching equation for k alone. [Violette's original record](https://oeis.org/A007593/internal) · [Prime and divisor-sum certificates](../ordinary-hyperperfect/verify_violette.py)

Because gcd(A,2(A−1))=1, k=3^b y with b≥17 and y coprime to 3. Multiplicativity gives E=σ(kU)−2kU=2k/A. Moreover

    σ(y)/y = 4(A−1)3^(b−17)/(3^(b+1)−1).

The denominator B in lowest terms divides y. For 17≤b≤49, eight denominators are even and impossible. Each of the other 25 cases has a recorded f|B and 0≤s≤b−17 together with distinct divisors of 3^(17+s)fp summing to 2f·3^s. Scale them by 3^(b−17−s)y/f. They now sum to E and are proper divisors of kU. Complementing them represents kU. [All 33 cases](violette-finite.json) · [Independent checker](verify_all_multipliers.py)

For b≥50 take the following 32 divisors, with p=129140227 and q=256572153302107. They sum to exactly 2·3³³.

| Divisor form | Exponents i |
|---|---|
| 3ⁱ | 0, 2, 5, 8, 9, 13, 15, 16, 17, 19, 21, 24, 25, 27, 28, 29, 30, 33 |
| p·3ⁱ | 0, 1, 2, 4, 5, 6, 7, 9, 10, 13, 14, 15 |
| q·3ⁱ | 0, 2 |

Scaling by y·3^(b−50) represents E. The director independently checked every entry, the exact sum, and the failure of all smaller t using all divisors of U times powers of 3. The search for the first t is supplementary; the displayed identity suffices for every b≥50. [Exact replay](verify_violette_rays.py) · [First-exponent result](violette-rays-independent.txt)

More generally, for a finite set R of odd 3-free divisor factors including 1, a finite graph decides whether a subset of the distinct d·3ⁱ, d∈R, sums to 2·3^t for some t. Use integer carries starting from 0. For each subset sum s of R with 3 dividing c+s take the edge c→(c+s)/3. Inductively 0≤c≤floor(sum(R)/2). The t processed digits account for the sum 3^t c when their lower digits are zero. The final digit can add 0 or 1, so success means reaching 2 or 1. A successful representation remains valid when all its exponents are increased equally. This finite decision does not assert success for every ray set.
