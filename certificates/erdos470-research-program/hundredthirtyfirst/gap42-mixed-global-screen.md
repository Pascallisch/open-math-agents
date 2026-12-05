# Global mixed-exponent screens for the 45V, E=42 equation

Assume every prime factor of V exceeds 42 and

    13σ(V)−15V=7.                                          (1)

These are necessary structural restrictions, not a solution or a complete rank-10 classification.

Equation (1) gives σ(V)≡1 mod3, σ(V)≡4 mod5 and σ(V)≡−V mod7. Also gcd(V,σ(V))=1 because any common divisor divides 7 but V is 7-free. For a prime power q^e||V, if e is odd then q≡1 mod3 and q≠−1 mod5,7. This follows by considering the corresponding geometric sum modulo 3,5,7.

## Number of odd-exponent blocks at rank 10

Let k be the number of odd-exponent blocks. It is at least 1, since an odd square has odd sigma whereas (1) forces σ(V) even. If k≥8, saturate the eight cheapest allowable odd-exponent bases and the two cheapest other bases. Their union is

    43,47,53,61,67,73,103,127,151,157.

Its exact product ∏q/(q−1) is less than 15/13. Since (1) requires I(V)>15/13, this is impossible. Thus 1≤k≤7 at rank 10, for arbitrary exponents and prime heights. The exact fraction is checked by `gap42_mixed_global_screen.py`.

There is an additional 2-adic self-consistency constraint. Let t=ν₂σ(V), which is the sum over odd exponent blocks of ν₂(q+1)+ν₂(e+1)−1. If k≥2, then t≥k≥2, so (1) mod4 gives V≡3 mod4. Consequently an odd number of the odd-exponent bases are 3 mod4, and at least one block contributes an extra factor 2: t≥k+1. Therefore

    V≡−7·15⁻¹ (mod 2^(k+1)),  in particular V≡7 (mod 8).

Also V≡3 mod13, so its squareclass is a quadratic residue mod13. For k=1, its unique odd-exponent base must be a square mod13; if that base is not 7 mod8, exact 2-adic valuation forces its exponent to be 1 mod4. No condition q≡7 mod8 is asserted for k=1.

## Squarefree rank and a directed-output conflict

For squarefree V, every base is 1 mod3 and the number of bases is even. The first 18 eligible singleton factors already have product below 15/13, so rank is at least 20. The first 20 eligible bases include 157 and 313, but 157|σ(313)=314. This violates gcd(V,σ(V))=1. Replacing either 157 or 313 by the next eligible prime 397 gives an optimistic 20-factor product still strictly below 15/13. Thus **squarefree V has at least 22 distinct bases**. This uses a prime-output conflict, not a numerical prime-height cutoff.

## A rank-free last-square filter

If V=Uq² and r=U/σ(U) mod7, equation (1) forces

    (1+r)q²+q+1=0 (mod7).

Here U and σ(U) are units mod7. The exact table is r=1→q≡5; r=4→q≡1 or3; r=6→q≡6; and r=2,3,5 have no unit solution. It is a cheap terminal-block presieve; it is not independent of the full mod-7 equation.

A real nine-base prefix illustrates the failure case:

    U=43·61·(59·71·83·89·101·113·131)².

It has gcd(U,σ(U))=gcd(σ(U),105)=1, σ(U)≡1 mod3, U≡5 mod7 and σ(U)≡6 mod7. Thus r=2 and no terminal square can satisfy (1), at any q. Its actual core 45U is deficient by 11321893379662561438665737212758. This is a genuine prefix, not a formal divisor-sum control or a candidate equality.

The code verifies all quoted exact fractions, the output conflict, residue table and prefix arithmetic. The squarefree ≥22 observation sharpens the director's prior ≥20 bound; it does not rule out rank 22 or nonsquarefree solutions.
