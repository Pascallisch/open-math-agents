# Excess 14: square-cofactor exponent menus and actual bad outputs

5 December 2026. Director construction of the fixed-base menus, their all-label form, and prime-level certificates. Team Nonexistence independently checked the congruences and the square-scope distinction. The literature scout independently checked the menus and located the direct [fixed-kernel predecessor](../literature/successor-character.md) in the project. This is an application of its character method, not an external novelty claim.

Let N=3H be odd with 3∤H, σ(N)=2N+14, and 5·7·89·97 dividing H. Assume **H is a square**. Name the full exponents of 5,7,89,97 by b,c,d,e. There is no assumption on the number of other prime factors, on the successful additive chain, or on the size.

Then:
- Every prime factor of c+1 is 1 modulo 3, and neither 7 nor 19 divides c+1. In particular **c≥12**.
- Every prime factor of e+1 is 1 or 11 modulo 12, and none of 11, 13 or 23 divides e+1. In particular **e≥36**.
- For b+1 and d+1, the prime 3 is allowed only to exponent one and all other prime factors are 1 modulo 4. Also 5 cannot divide d+1.
- The unique fresh supplier of the factor 7, if its base is 1 modulo 7, must be 1 modulo 28.

Neither the square assumption nor these necessary conditions are a complete solution. In the exact equation the square assumption is equivalent to H≡1 mod 4: 2σ(H)=3H+7, and σ(H) is odd exactly for odd squares. The nonsquare lane has H≡3 mod 4 and is not excluded.

## Character calculation at every cyclotomic label

The exact equation is 2σ(H)=3H+7. It gives 3∤σ(H) and gcd(H,σ(H))=7 because 7|H and H is odd. For every odd prime r|σ(H), r≠7, the congruence 3H≡−7 mod r gives the split condition (−21/r)=1, using square H. Consequently for every divisor F of σ(H) coprime to 7, quadratic reciprocity gives the necessary equality
\[
\chi(F)=(−1/F)(F/3)(F/7)=1.
\]
Here the first symbol is the usual sign determined by F mod 4. Every fixed block is free of 7 since its exponent is even, and the possible orders of its unit base modulo 7 are even (base 7 has sum 1 mod 7). All four are also 3-free.

If j>1 divides an odd successor, the full cyclotomic factor Φ_j(p) divides the block. Recall Φ_j(1)=ℓ when j=ℓ^k and 1 otherwise, and Φ_j(−1)=1 for odd j>1. At p=7, the mod 4 and mod 7 values are 1, and the mod 3 value is Φ_j(1). Thus all prime labels must be 1 mod 3. At p=97 the mod 7 value is 1; the mod 4 and mod 3 values are Φ_j(1), giving labels based on ℓ=1 or 11 mod 12. In both cases all mixed labels pass these *aggregate character* tests.

For p=5,89 the mod 3 value is 1 and the mod 4 value is Φ_j(1). Modulo 7 their base is 5 of order six. For every odd length n, its geometric sum is 1, 3 or 4 modulo 7 for n=1,3,5 modulo 6, respectively. Thus its Legendre sign modulo 7 is −1 exactly when 3|n. Factor the geometric sum over all j>1 dividing n. Inverting that divisor product shows that the mod 7 sign of Φ_j(p) is −1 at j=3 and +1 at every other odd label. The label 3 passes after including the mod 4 sign, while 3^k for k≥2 fails. For all other prime-power labels the mod 4 sign enforces ℓ=1 mod 4. Again all mixed labels pass this aggregate check.

These menus are exact for character checks of all cyclotomic factors of the four fixed blocks. They are only necessary for prime-by-prime splitting, as the following checks demonstrate.

## Actual prime obstructions

The short [integer replay](e14-factorwise.py) checks actual prime divisibility and characters. Φ_7(7)=29·4733 has aggregate character +1 but both factors are inert, and Φ_19(7) has inert output 419. In contrast, the whole Φ_13(7)=16148168401 is prime by trial division and splits. This is a local positive control, not an excess solution.

For base 97, Φ_11(97) is divisible by the prescribed input 89, impossible by gcd(H,σ(H))=7. Meanwhile Φ_13(97) has inert output 53 and Φ_23(97) has inert output 47. The first possible prime label is therefore at least 37. Finally Φ_5(89) has inert output 131. Each bad label excludes **every** successor divisible by it, not just the exponent equal to that label minus one.

## The one moving supplier

As established in the [independent local audit](duet23-low-excess-audit.md), v₇(σ(H))=1 because c≥2. Exactly one fresh block q^a supplies it. If q≡1 mod 7 then 7|(a+1), and F=Φ_7(q)/7 is an allowed unramified divisor. Since q≡1 mod 7, the binomial sum gives Φ_7(q)≡7 mod 49 and F≡1 mod 7. Also F≡1 mod 3 for either unit residue of q. Modulo 4 the sign (−1/F) is +1 exactly when q≡1 mod 4: the seven-term sum is 3 or 1 mod 4 as q≡1 or 3, and one divides by 7≡−1. Hence q≡1 mod 28. This is a restriction on the actual unique supplier, not a claim that every q in that class works.
