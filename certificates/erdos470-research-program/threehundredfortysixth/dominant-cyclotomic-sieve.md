# R346 — a height-uniform sieve for dominant bases at odd excess 3, 5 and 7

Let N be odd weird, E=σ(N)−2N∈{3,5,7}, and let the full block p^a exactly dividing N be dominant, p^a>N/p^a. The count up to X of prime bases p compatible with at least one such N and any exponent a is
```text
E=3:  O(X/(log X)^(5/2)),
E=5:  O(X/(log X)^2),
E=7:  O(X/(log X)^2).
```
Constants are independent of a and every cofactor. In particular these sets have convergent reciprocal sums with tails O((log X)^(-3/2)) at E=3 and O((log X)^(-1)) at E=5,7. This constrains the possible **bases** of the dominant block, not the other prime factors, and does not prove that a candidate exists or exclude nondominant candidates.

## Square equations and shifted residues

By R345, writing N=p^a m² and F=1+p+⋯+p^a, we have
```text
p≡1 (mod 8),    a≡E+1 (mod 8),    2m²=F−pE.
```
Reduction at p≡−1 and +1 gives two new square tests:
```text
m²≡D+=(E+1)/2 (mod (p+1)/2),
m²≡D−=(a+1−E)/2 (mod (p−1)/2).
```
For any odd auxiliary prime r where D+ is a nonresidue, this forbids p≡−1 (mod r); the D− analogue forbids p≡1. The two residues are distinct irrespective of any correlation between their characters. The D+ test gives a uniform half-dimension at E=3 and E=5; at E=7 it is trivial. A fixed nonsquare D− gives another half-dimension; this latter assertion does not sum uniformly over changing a.

At E=3 the least possible prime factor 3 is absent, because 3 itself would represent E. Modulo 3 the square equation forces p≡1 and a≡1, recovering p≡1 and a≡4 modulo 24. The odd t=(p+1)/2 is 1 modulo 4, and 2 is a square modulo t, so Jacobi (2/t)=+1 forces t≡1 modulo 8. Thus p≡1 modulo 16. Now the D− congruence modulo 8 forces (a−2)/2≡1 modulo 8, giving the strengthened simultaneous restriction p≡1 and a≡4 modulo 48.

At E=5 and p≡2 modulo 3 the square equation first forces 3|m. The test D+=3 shows v₃(t)=1 since 3 has no square root modulo 9. The remaining t/3 is 3 modulo 4 and its Jacobi symbol (3/(t/3)) equals +1, hence t/3≡11 modulo 12. This gives p≡2 modulo 9; the original square equation modulo 9 becomes 2^(a+1)−1≡1 and forces a≡0 modulo 6. Therefore a≡6 modulo 24 in this branch.

## Two dyadic cyclotomic fibres

Let r be an auxiliary odd prime, and suppose p modulo r has order d=4 or 8. Write ζ for an abstract primitive root of that order. On the fixed dyadic exponent class for each E, reduce v=(F−pE)/2 by p↦ζ. Any actual p must have v square or zero at its residue. The table lists the resulting expression and its norm (product of all d-th primitive-root values).

| E | d | v | Absolute norm |
|---:|---:|:---|:---|
| 3 | 4 | (1−3ζ)/2 | 10/4 |
| 7 | 4 | (1−7ζ)/2 | 50/4 |
| 3 | 8 | ζ(ζ+2)(ζ−1)/2 | 34/16 |
| 5 | 8 | ζ(ζ²−5)/2 | 676/16 |
| 7 | 8 | (1−7ζ)/2 | 2402/16 |

The respective reductions of F for d=8 are ζ+ζ²+ζ³ at a≡4, ζ³ at a≡6, and 1 at a≡0, all modulo 8. The E=5 row also has relative norm v(ζ)v(ζ⁻¹)=26/4 in Q(√2). This is not a square there: an element x+y√2 with square rational has xy=0, and neither 13/2 nor 13/4 is a rational square. Thus all five entries v are nonsquares in their cyclotomic field, four by absolute norm and one by relative norm.

There are already elementary progressions giving weaker sieve dimensions 15/8, 7/4, 11/8. At order 4 the absolute product is negative as a quadratic character in one quarter of all auxiliary-prime classes (for E=3 and E=7). At order 8 the absolute product for E=3 or E=7 is negative in one eighth, forcing a root to fail. For E=5 the reciprocal pair product is negative in one eighth, and opposite roots have equal characters since −1 is square. Exactly two roots then fail. The class fractions follow from the elementary supplementary laws and Dirichlet progression densities. [Literal checks](local-replay.out) compute all indicated residue fractions and replay geometric residues and products at auxiliary primes up to 100,000. They are controls, not evidence that a candidate was exhaustively searched.

## Full half-dimension per cyclotomic fibre

For a fixed row let K=Q(ζ), L=K(√σ(v): σ∈Gal(K/Q)), G=Gal(L/Q), H=Gal(L/K). L/Q is Galois by taking all conjugates. Exclude the finitely many primes where the relevant denominators or norms vanish or L ramifies. At r split in K, a chosen Frobenius element h∈H determines the quadratic character at each root by its sign on the corresponding √σ(v). As h varies in H, each sign is negative on half of H, because σ(v) is a nonsquare. Independence of signs is not needed. The **number** of negative signs is invariant under G-conjugation, which permutes the roots. Extend this number by zero outside H, as nonsplit r have no primitive d root for d=4 or 8. Its group average is φ(d)|H|/(2|G|)=1/2. Chebotarev for the fixed fields, in harmonic weights by partial summation of the prime-counting form, therefore gives
```text
sum over r≤y of (number of these forbidden root residues)/r
    = (1/2) log log y + O(1).
```
Order 4, order 8, p≡−1 and primality's p≡0 are disjoint fibres. Add the corresponding contributions, namely 1 from primality, 1/2 from D+ at E=3 and 5, and 1/2 per applicable cyclotomic row. The dimensions are 5/2, 2 and 2. These fields and exclusions do not depend on any exponent beyond its known class modulo 8.

## Another half-dimension per fixed odd divisor of a+1

For these prime excesses, weirdness implies E∤N, hence gcd(N,σ(N))=1. As in R345, every r|σ(N) satisfies χ_{−8E}(r)=+1. Let d>1 be an odd divisor of a+1. At r≡1 modulo d with χ_{−8E}(r)=−1, all φ(d) residues p of exact order d give r|F, and thus are forbidden. The character has conductor 8E, and is nontrivial on r≡1 modulo the odd d. For example, CRT can hold r fixed modulo lcm(d,E) while changing the primitive character modulo 8. Consequently this set of primes has density 1/(2φ(d)), and contributes another half-dimension. Distinct orders and the shift ±1 remain disjoint. A fixed even a thus supports the independent extra exponent
```text
((τ(a+1)−1) + 1_{D− nonsquare})/2
```
in the denominator power of log X, where here a≥E+1 so D−≥1. The estimate is also uniform for any fixed finite chosen divisor menu among all a meeting that menu; it does not license adding a menu that grows with X. Examples with the minimum even heights a=4,6,8 have dimensions 3, 5/2, 3 respectively.

## Upper-sieve justification

Use only a fixed finite menu of the above fibres. Let ρ(r) be the number of forbidden residues at each auxiliary prime, including residue zero, discarding any finitely many small primes needed so r>2ρ(r). The weighted sums above give ∑_{r≤y}ρ(r)/r=κ log log y+O(1), with ρ bounded. For squarefree d on the remaining primes, write g(d)=∏_{r|d}ρ(r)/r and f(d)=∏_{r|d}(1/g(r)−1). With z=X^(1/10), the standard Selberg upper-weight argument gives X/G(z)+O(z^6) candidates p>z, where G(z)=∑_{d≤z}μ²(d)/f(d) is restricted to these primes.

For clarity, take weights supported on such squarefree d≤z, with λ₁=1. Squaring ∑_{d|P(n)}λ_d majorizes the survivor indicator, where P(n) is the product of auxiliary primes at which n meets a forbidden residue. Expanding, CRT counts n at each condition with main term Xg([d,e]) and error at most ρ([d,e]). Put y_r=∑_{r|d}g(d)λ_d. The expanded quadratic form is ∑_r f(r)y_r², since g([d,e])=g(d)g(e)/g(gcd(d,e)) and 1/g(k)=∑_{r|k}f(r). The choice y_r=μ(r)/(G(z) f(r)) gives λ₁=1 by finite Möbius inversion and minimizer 1/G(z). Also |λ_d|≤1/(g(d)f(d))≤d, since r>2ρ(r). Thus the total CRT error is bounded by z^6.

Euler-product mass on primes r≤z^ε is ≍(log z)^κ for fixed ε. With weights proportional to 1/f(d) over these squarefree products, the mean of log d is exactly ∑_{r≤z^ε}g(r) log r=O(ε log z), by bounded ρ and the elementary Chebyshev estimate. Pick fixed ε small enough for at least half the mass to have d≤z. This gives G(z)≫(log z)^κ. The discarded primes p≤z and z^6 error are negligible. Partial summation gives the stated reciprocal tails.

Director derivation and independent arithmetic controls. Team Nonexistence independently verified the shifted-square statements, cyclotomic products and disjointness, exponent scope, and Chebotarev refinement. No new numerical size exclusion or full resolution is claimed. The strategic open question is whether a comparable restriction can be imposed on several high blocks of the *same* hypothetical N, instead of just its unique possible dominant block.
