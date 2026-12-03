# Which primes can divide one plus an exponent?

Suppose an odd positive integer N satisfies σ(N)−2N=15s², with s odd and positive. Then N is a square. Fix an exact prime power pᵉ in N. The following test on the prime divisors of e+1 holds at **every size and number of prime factors**. It applies to all such N, including ones that are semiperfect.

For each odd prime p, look up three signed numbers and multiply them to get D(p).

| Residue of p | 1 mod 8 | 3 mod 8 | 5 mod 8 | 7 mod 8 |
|---|---:|---:|---:|---:|
| First factor | 2 | −1 | −2 | 1 |

| Residue of p | 0 mod 3 | 1 mod 3 | 2 mod 3 |
|---|---:|---:|---:|
| Second factor | 1 | −3 | 1 |

| Residue of p | 0 mod 5 | 1 mod 5 | 2 mod 5 | 3 mod 5 | 4 mod 5 |
|---|---:|---:|---:|---:|---:|
| Third factor | 1 | 5 | −1 | −1 | 1 |

**At excess 15 or 135, every prime ℓ≥7 dividing e+1 satisfies (D(p)/ℓ)=+1.** The same conclusion holds whenever s has no prime divisors outside 3 and 5. For example D(7)=3, D(109)=6 and D(137)=−2. At p=109 this excludes every exponent congruent to 6 modulo 7, since 6 is a nonsquare modulo 7.

For general s there is one precise exception. If (D(p)/ℓ)=−1, some prime r dividing both s and N has (−30/r)=−1 and divides 1+p+⋯+p^(ℓ−1). For each fixed r and p at most one prime ℓ can arise. If p≡1 modulo r, it must be ℓ=r. Otherwise it must be the multiplicative order of p modulo r. Thus only finitely many primes ℓ can be exceptions for fixed s and p.

## Proof

For ℓ≥7 prime, put S=1+p+⋯+p^(ℓ−1). Since ℓ divides e+1, S divides σ(pᵉ), hence σ(N). Also S is coprime to 30. It is odd. For t=3 or 5 the cases p≡0, p≡1 and p of order greater than one modulo t give S≡1, S≡ℓ, and S nonzero, respectively. In the last case the order divides t−1 and cannot divide ℓ.

Write N=x². Each prime r dividing S satisfies (2x)²≡−30s² modulo r. Thus a prime with (−30/r)=−1 dividing S must divide s and x. Since S≡1 modulo p, such an r differs from p. The order assertion follows from the geometric sum formula. In particular, a negative Jacobi symbol (−30/S) forces one of the specified exceptions.

It remains to compute this Jacobi symbol. Quadratic reciprocity gives (−30/S)=(2/S)(S/3)(S/5). For the factor at 3, the geometric sum is ℓ modulo 3 if p≡1, and 1 otherwise. This gives (−3/ℓ) or 1. At 5, p≡1 gives (5/ℓ). If p≡2 or 3, then p²≡−1. The sum is 1 or p according as ℓ≡1 or 3 modulo 4, which gives (−1/ℓ). Both remaining p classes give 1.

For the factor at 2, use p²≡1 modulo 8 and S≡1+(p+1)(ℓ−1)/2 modulo 8. Evaluating (2/S) for the four odd residue classes of p gives precisely the first row of the table. Multiplication proves (−30/S)=(D(p)/ℓ).

## Consequence for the possible exponents

Among the 32 invertible residue classes of p modulo 120, only 83, 107 and 119 give D(p)=1. In the other 29 classes, for fixed p and s the necessary condition leaves a set of even exponents of natural density zero. The quadratic character of D(p) takes value −1 on sixteen of the 32 prime residue classes modulo 120. The sum of reciprocals of primes in each such class diverges by Dirichlet's theorem on primes in arithmetic progressions in its reciprocal-sum form. Removing the finitely many prime exceptions preserves divergence. For any finite subset of these primes, the Chinese remainder theorem bounds the proportion of even e by the product of their factors 1−1/ℓ. These products tend to zero. The density statement allows individual exponents of arbitrarily large size.

Run `python -BI verify.py` from this directory. The checker tries all unit pairs of residues and the bases 3 and 5, compares geometric sums with the table by Jacobi symbols, and tests actual prime representatives by Euler's criterion. Codex derived the result and ran the checks. [Complete residue table](results.txt) · [Earlier restriction at the base 7](../norm/README.md)
