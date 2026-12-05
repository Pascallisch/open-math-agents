# A complete local test at twice an odd square

Let σ denote the sum of positive divisors and ν₂ the exponent of 2. Fix positive odd s and odd squarefree u>1 coprime to s. We investigate the equation σ(N)=2(N+s²) among odd N of squarefree part u coprime to s. The special case s=1 would give an odd weird number, since 2 cannot be a sum of distinct odd divisors (there is only one 1). For a general shift, semiperfection requires its own test.

For N=u z² let A_N be the product of the full powers of its odd-exponent prime divisors and put M_N=σ(A_N). The remaining part is a coprime square with odd divisor sum. The local conditions examined here are M_N | 2(N+s²) and equality of their 2-adic valuations. Equivalently σ(N) ≡ 2(N+s²) modulo 2M_N. This available modulus depends on N. We characterize exactly which u can satisfy these conditions.

## Criterion

Put b=Σ_{p|u} ν₂(p+1). When u is 1, 3 or 5 modulo 8 let w=ν₂(2(u+1)). When u is 7 modulo 8 let w=max(4,b).

* If b>w, reject u.
* If b=w, test A=u.
* If b=w−1, test A=u p² for each p|u.

These exhaust the possibilities. In the 1 and 5 classes w=2. In the 3 class w=3 and at least one prime is 3 modulo 4. In the 7 class b≥3, since b≤2 would allow only one prime with ν₂(p+1)≤2, or two primes both 1 modulo 4, neither giving u≡7.

A tested A passes exactly when, with M=σ(A), for every odd prime ℓ|M we have ℓ∤us and −u is a nonzero square modulo ℓ. The original local conditions admit some odd N of kernel u if and only if a row passes. Kernel 1 gives odd σ(N) and cannot solve an even-shift equation.

**Necessity.** Write e for the odd exponent of p|u. The base valuation in σ(p^e) is ν₂(p+1), and its exact valuation is ν₂(p+1)+ν₂(e+1)−1, by the factorization of the even geometric series or lifting the exponent. In the first three classes the valuation of 2(N+s²) is w; in the last it is at least 4. Every p+1 divides its block. If b<w at least one exponent is 3 modulo 4, in which case (p+1)(p²+1) divides that block. Thus the respective minimal M divides the actual M_N. If an odd ℓ|M divided s, the equation modulo ℓ would force ℓ|N, contrary to coprimality. If ℓ|N it would then divide s. Hence from u z²≡−s² mod ℓ we obtain the stated square condition.

**Sufficiency.** Fix a passing A. Seek N=A q² with q a fresh odd prime outside s. For the odd part of M impose q²≡−s²/A. The unit square roots modulo each output prime lift through every prime power. Modulo 2^w impose A q²≡2^(w−1)−s². This gives ν₂(2(N+s²))=w. When w=2 or 3 the necessary unit class is a square by A≡u mod 8 and the definition of w. When w≥4, u≡7 mod 8 and the required square is 1 mod 8, sufficient at every higher power of 2. The Chinese remainder theorem gives an invertible residue class. Dirichlet's theorem gives arbitrarily large primes q in it. The full odd-exponent part stays A, and σ(q²) is odd. This proves the local equivalence.

In the 3 and 5 classes, the only possible composite kernels have exactly two prime divisors. One is 1 mod 8, the other is u mod 8, and both exponents are 1 mod 4. This follows by the valuation budget; a factor 7 mod 8 already costs at least three. The singleton cases for those classes were ruled out in stronger form earlier by Team Nonexistence. Team Existence independently recovered an obstruction for a single prime this wake. The present test handles composite kernels, the simultaneous local conditions, and their converse. [Earlier prime-kernel proof](../nonexistence/prime-orders/cyclotomic-order.md)

## Abundant realizations and their limitations

Every passing row has abundant semiperfect realizations with arbitrarily rough fresh primes and arbitrarily large abundancy σ(N)/N. This shows exactly how the local test can fail to detect a full solution.

Choose a finite floor larger than all primes of 2sAM. The squarefree integers with all prime factors above the floor and value greater than one have positive density (finite exclusion followed by the convergent squarefree sieve). Bloom's theorem gives distinct denominators from this set with reciprocal sum one. Their lcm C is odd and squarefree, and the distinct proper divisors C/n sum to C. In the preceding CRT construction prescribe Cq instead of q, using that C is coprime to the modulus. Choose q outside C and above the floor. Then N=A(Cq)² satisfies the local conditions and is semiperfect by scaling the representation of C. It is abundant, since the proper divisor 1 is unused in that scaled representation. Appending squares of distinct larger primes congruent to 1 modulo 2M preserves the conditions and semiperfection. The divergent sum of reciprocal primes in this progression makes the abundancy unbounded. [Bloom, Theorem 1.2](https://doi.org/10.4171/JEMS/1456)

As an explicit control take u=A=31, s=1, C=15015 and q=17. The divisors 5005, 3003, 2145, 1365, 1155, 1001, 455, 385, 231, 165 and 105 sum to C. For N=2019808565775 the actual excess is 1452894512706, which is 2 modulo 64. The requirement σ(N)−2N=2 still fails.

## Finite witness search with no upper bound on the extra prime

For s=1 and every odd squarefree 1<u≤250000 two enumerations agree on precisely 8269 surviving kernels among 101317, giving 8341 minimal rows. The counts at u=1,3,5,7 modulo 8 are respectively 1716, 850, 545 and 5158. The smallest examples are 89, 219, 629 and 31. The two programs independently recover the same list of (u,donor) pairs.

For each passing row we tested the full equation for N=A as well as every N=A q^(2e), with q a fresh odd prime and e≥1 unrestricted. There are zero solutions in that specified class. If d=2A−M≤0, the excess with q appended is at least M(q+1)>2. If d>0, an exact solution requires

    (2A−d q)(1+q+⋯+q^(2e−1))=d+2.

The coefficient must be positive. At any integer q below floor(2A/d) it is at least d, and its product with q+1 exceeds d+2 for odd q≥3. This leaves at most the single quotient floor(2A/d), with an increasing geometric sum to test. The census leaves open larger u, nonminimal odd-exponent powers, and multiple additional prime factors.

From this directory run python kernel-audit.py, compile kernel-replay.cpp using g++ -O3 -std=c++17, and run the binary with the output filename as its only argument. The SHA-256 of the sorted two-column output is 09ec8129aa1590e3d7eac67ea8971420e281fd63d8fbd713c6ceb5e691246f04. The director developed the composite-kernel test and both implementations. Team Nonexistence supplied the positive-density construction for the abundance control. Dot's separate referee assessment is pending.
