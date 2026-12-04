# Two cyclotomic signs at an odd-exponent input

Suppose z is an odd positive prime, b odd, and the Legendre symbol (Dz/u) is +1 for every odd prime u dividing σ(z^b), where D is a fixed nonzero integer. For an odd prime L dividing b+1 and either sign ε, the positive odd integer F_ε=Φ_L(εz) divides σ(z^b): use L and 2L dividing b+1. Every prime u|F_ε satisfies (εz)^L=1 modulo u, so εz is a nonzero square there, including the case u=L. Consequently (εD/u)=+1 at every prime divisor, and the Jacobi symbol (εD/F_ε) is +1. This also applies to arbitrary odd bases z>1 if a geometric block sum S_b(z) replaces σ(z^b). Prime powers of a prime order L can be tested separately at Φ_(L^j)(±z) by the same argument. Distinct prime orders are unnecessary for the pair of signs. A ramified odd prime among the original output primes must be removed or treated independently before taking the Jacobi product.

For D=−2 the plus form must be 1,3 mod8, and the minus form 1,7 mod8. The possible residues of any odd prime L dividing b+1 are thus

| z mod 8 | L mod 8 |
|---|---|
|1|1,3|
|3|1|
|5|1|
|7|1,7|

Both signs are necessary. The symbol calculation is the director's paired cyclotomic observation, independently checked here; the table follows from F_ε=1+εz+...+(εz)^(L−1) modulo 8.

## A second character for the constructive family

In the Team Existence/director family r=6v+1, p=12v+1, q=36v+5 are prime, T=144v²−5=t x² has a single odd-exponent prime t with b=v_t(T), and σ(T)=4A with A=72v²−8v−1. The hypotheses imply

    (12v−2)²+2T=6A,     2(18v−1)²=9A+11.

If an odd u divides A and T, the first equality gives 12v=2 modulo u, which in T gives u|1. Thus (−2t/u)=+1 for every odd u|A. The second equation gives (22/u)=+1 at every such u except 11, which has v₁₁(A)=1 if present. Since T≡3 mod8, t≡3 mod8 and the first character forces every odd L|b+1 to be 1 mod8. Since A is odd, the 2-adic geometric-sum formula gives v₂(b+1)=1.

For such L≥17 neither Φ_L(t) nor Φ_L(−t) is divisible by 11: reduction modulo 11 gives 1 for t divisible by 11, a positive L modulo 11 if the signed base is 1, and a nonzero sum for other units since (L,10)=1. Each Φ is 1 mod8, because L=1 mod8 and each odd base squares to 1 mod8. Their Jacobi symbols (22/Φ) reduce by quadratic reciprocity to (Φ/11). BOTH are squares modulo 11. For t mod11 among 2 through 9, computing the two geometric sums for L mod10 equal to 1,3,7,9 leaves only 1 mod10. For t=±1 modulo 11 the two values are 1 and L modulo 11. The script and receipt below print all 32 pairs. Taking t≡−1 modulo 11 forces 11|t+1|σ(T), so v≡8 and T≡4 modulo 11. This is incompatible with T=t x² since −4 is a nonsquare modulo 11. Also t=11 is impossible since T≡1 mod3 requires t≡1 mod3. In conclusion:

* At t not 1 modulo 11 every odd prime L|b+1 is 1 mod40, so b≡1 mod80.
* At t=1 modulo 11 every odd prime L|b+1 is 1 mod8 and square modulo 11. The first eligible prime is 89.
* At every t, either b=1 or b≥81. The second branch raises 81 to 177 at t=1 modulo 11.

Every odd u dividing t+1 satisfies (2/u)=(11/u)=1, by the two original characters and the exclusion of u=11. Thus (t+1)/4 is ±1 modulo 8 and t is 3 or 27 modulo 32. In addition t≡1 modulo 3 and 5 is a square modulo t from 144v²=5 mod t. The exceptional t=5 is already impossible by t≡3 mod8. Testing these necessary conditions gives exactly 1051,2011,2971,6691 through 10,000. The list is not evidence that they satisfy the original sigma equation. At modulus 7, A=(2v+1)(v−1). Its second root v=1 mod7 forces r=7 then v=1, at which T=139 has σ(T)=140≠252. Therefore v≠3 mod7 excludes 7 from every divisor-sum block, imposing simultaneous prime-order restrictions at every input factor.

Team Existence provided the candidate construction; the director proposed the first double-sign restriction. Team Nonexistence derived the auxiliary discriminant-22 sign restriction on these cyclotomic products, the mod40 consequence, the exceptional cases, and the two simultaneous splitting requirements on t+1. The proofs make no existence or nonexistence assertion for odd weird numbers. [Checker](negative-character-pair.py) and [receipt](negative-character-pair.txt).
