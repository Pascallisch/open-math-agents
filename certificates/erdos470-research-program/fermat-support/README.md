# A common prime in an odd abundant number and its divisor sum

Write σ(N) for the sum of the positive divisors of N and E = σ(N) − 2N. An odd prime q is a Fermat prime if q − 1 is a power of two. Such a prime has the form Fⱼ = 2^(2ʲ) + 1. The primality of the Fermat numbers from any unsolved case plays no role here.

**Theorem.** Suppose N is odd and abundant. If every odd prime divisor of σ(N) is a Fermat prime, then 3 divides σ(N), and **3 or 5 divides both N and σ(N)**. If 3 does not divide N, then 5 divides both, at least five distinct prime divisors of N are 2 modulo 3, and 3⁶ divides σ(N). The last two bounds are attained simultaneously.

Consequently every odd abundant integer with gcd(N,E,15) = 1 has a non-Fermat odd prime dividing σ(N). In particular a witness at excess 2, 14 or 22 must pass this test at every size and with any exponents. For excess 2, its neighbor N+1 must contain the non-Fermat prime.

## Which input primes can occur

Suppose pᵉ exactly divides N and an odd prime ℓ divides e+1. The geometric sum Φ = 1+p+⋯+p^(ℓ−1) divides σ(N). If ℓ divides Φ then p ≡ 1 modulo ℓ and ℓ occurs just once in Φ by binomial expansion. Every prime q ≠ ℓ dividing Φ has p of order ℓ modulo q. Since Φ is odd and greater than ℓ, such a q exists. Its predecessor is divisible by ℓ. This contradicts the Fermat hypothesis, so every e+1 is a power of two. In particular p+1 divides σ(N). Exponents at least three also require p²+1 to divide σ(N), and exponents at least seven require p⁴+1.

## An upper bound covering every large prime

Let A be the permitted odd Fermat primes and define S to be all even m whose odd prime factors lie in A. Every input p has m = p+1 in S. The entire reciprocal sum over S is at most the product of 1+2^(−2ʲ) over the allowed Fermat indices. Indeed the sum over positive powers of 2 starting with 2 is 1, and each odd Euler factor is 1/(1−1/Fⱼ) = 1+2^(−2ʲ). The finite products telescope by successive differences of squares. Their product over all indices j≥0 is 2. Removing index 0 gives 4/3, and removing index 1 gives 8/5.

Put B = 10⁶. Compute all m≤B in S and their reciprocal sum T. If M is the corresponding upper bound 2, 4/3 or 8/5, then every set of remaining input primes has

    sum 1/p ≤ ((B+1)/B) (M−T) = u.

In fact m>B gives 1/(m−1) ≤ ((B+1)/B)/m. Each remaining input has index σ(pᵉ)/pᵉ < 1/(1−1/p). The product of 1−1/p for a finite set is at least 1−sum 1/p, so 1/(1−u) bounds the entire remaining index.

For each prime predecessor p of a small m, we maximize its index by taking exponent one when p²+1 contains a forbidden output, or exponent three if p²+1 passes and p⁴+1 fails. These two alternatives exhaust the small primes in the three rows below. The Fermat primes up to p²+1 are tested by exact division. The next candidate 2³²+1 equals 641·6700417, and the following one exceeds B²+1. Only 3 and 7 reach the fourth-power test. Omitting a specified input removes its entire factor from the product.

| Allowed odd outputs | Inputs omitted | Small shifts | Prime predecessors | Small cube-eligible bases before omissions | Upper bound for σ(N)/N |
|---|---|---:|---:|---|---:|
| Fermat primes other than 3 | none | 261 | 50 | 3, 7 | 1.98071 |
| All Fermat primes | 3 and 5 | 976 | 256 | 3, 7 | 1.963 |
| Fermat primes other than 5 | 3 | 364 | 100 | none | 1.930 |

Every bound in the last column is strict and uses exact rational arithmetic. The first row forces 3 into σ(N) whenever N is abundant. When 3 is absent from N, the second row forces 5 into N, and the third forces 5 into σ(N). Since common divisibility of N and σ(N) is equivalent to common divisibility of N and E, this also proves the excess criterion.

## The primes supplying the factor 3

For each input r ≡ 2 modulo 3, its contribution to the 3-adic valuation of σ(N) is exactly the valuation of r+1. The other factors r²+1, r⁴+1, … in its divisor sum are 2 modulo 3. The other input primes contribute zero. Write k for the number of these r and r₁ for the smallest. The first table row bounds the index of the part of N coprime to their product by U = 1.98071 < 103/52. For the remaining k primes, their reciprocal sum is at most k/r₁. If r₁ ≥ 104k the resulting full index is less than (103/52)/(1−1/104) = 2. Thus **r₁ < 104k**. If 3 divides σ(N) exactly once, k = 1 and stripping the allowed factors from (r₁+1)/3 leaves only

    5, 11, 23, 29, 47, 59, 101.

Each of these r occurs to exponent one. Its square plus one contains a forbidden factor.

If 3 is absent from N, the finite product behind U loses its full 3³ factor, whose index is 40/27. The first four possible primes 2 modulo 3 are 5, 11, 17, 23. If k≤4 their combined index is at most the product of (p+1)/p for this list. At equality of an actual prime with its listed lower bound, its square plus one contains a non-Fermat factor and its exponent is one. For any larger prime r>p its saturated index r/(r−1) is already at most (p+1)/p. If k=5 and the total valuation is at most five, all five primes have 3 dividing r+1 only once. Their first five lower bounds are then 5, 11, 23, 29, 41. The same argument applies. In both cases the full index is less than 1.94. For k≥6, the valuation is at least six directly. This proves both lower bounds.

The sharpness control has 103 digits. It contains exactly the five primes 5, 11, 17, 23, 29 in the residue class 2 modulo 3 and its divisor sum has 3-adic valuation six. Its 35-prime factorization and 58 distinct proper divisors whose sum is its positive excess are recorded. Omitting those divisors from the proper divisors gives an exact sum of N. This control is semiperfect. [Factorization and subset certificate](control.json)

The director derived the product bound and the common-divisor criterion while checking Team Nonexistence’s study of Fermat divisors of σ and Team Existence’s smooth-shift constructions. The two implementations independently enumerate the small cases. One generates smooth shifts, the other scans all 500,000 even shifts, sieves the primes and checks divisor sums directly through 99,999. Dot’s separate adversarial review is pending. The existence of an odd weird number remains open.

    python -BI fermat_support.py
    python -BI audit.py

[Primary calculation](fermat_support.py) · [Independent replay](audit.py) · [Recorded output](verification.txt)
