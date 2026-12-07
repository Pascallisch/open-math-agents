# Exterior prime exponents at a specified actual excess

The director's finite-group application, 7 December 2026. The group theory used here is classical. The numerical character obstructions apply at arbitrary exterior rank, exterior heights and old height b; specializations of the exact E942 equation cover other families as well.

## A fixed congruence with variable heights

Let N=V (∏x_i^{b_i}) L be a unitary product, with the x_i distinct prime bases. For a fixed actual E=σ(N)−2N put S=σ(V), g=gcd(2V,S). Necessarily g|E. Take M=S/g and A=(−E/g)(2V/g)^{-1} mod M. Suppose A and the x_i are units modulo M. Then the fixed necessary congruence for L to be a kth power is

    A ∈ G^k ⟨x_i⟩,                 G=(ℤ/Mℤ)^×.

Indeed it is exactly ∏x_i^{b_i} Y^k=A for a unit Y. The subgroup allows any integer powers; by adding orders of the elements, each b_i can be made positive. Fixed progressions b_i=b₀ᵢ+dᵢjᵢ can be handled by dividing A by ∏x_i^{b₀ᵢ} and using the generators x_i^{dᵢ}. The statement classifies this one congruence only. The other factors of σ(N), the true numerical equality, and the divisors available to represent E impose further conditions.

## Complete test on the physical sparse prefix

Use V,x and H_b=Vx^b from the [prefix theorem](physical-core-all-heights.md), with E=630 or 942. The [exact elementary replay](check-fixed-core-powers.py) checks g=6, the two units A, and

    M=2^31 · 11⁴ · 13 · 17 · 31 · 47 · 61 · 263 · 311 · 499 · 8539 · 2961121 · 43398101.

For either actual E and any k≥1, the fixed congruence x^b Y^k=A is soluble for positive b and a unit Y **if and only if gcd(k,930)=1**, where 930=2·3·5·31.

For necessity, take t prime dividing k, and for a prime ℓ|M with t|(ℓ−1), apply the character u↦u^((ℓ−1)/t) modulo ℓ. It gives χ(x)^b=χ(A). For t=2, modulus 31 at E=630 or 11 at E=942 gives χ(x)=1 and χ(A)=−1. For t=3 the same incompatibility occurs modulo 8539 (the value on A is 2552 at both targets). For t=5, use modulus 61 (χ(A)=20 or 9). For t=31, modulo 311 the two targets force b≡11 or 8 mod 31, respectively; modulo 2961121 they force b≡29 or 28. These are contradictions for the same b.

For sufficiency, decompose G into its primary factors. At t∤k the kth-power map is an automorphism on its t-primary subgroup. Every prime t outside {2,3,5,31} dividing |G| occurs in exactly one cyclic odd-prime-power unit component, as shown below. At its displayed modulus m the replay checks x^(φ(m)/t)≠1, so x generates that entire t-primary part, including higher t powers. Thus A can be realized there by a suitable power of x. The conditions on b across the primary parts are compatible by the Chinese remainder theorem. The 2-primary part is covered since k is odd.

| t | 11 | 23 | 83 | 131 | 199 | 1423 | 433981 |
|---|---:|---:|---:|---:|---:|---:|---:|
| m | 11⁴ | 47 | 499 | 263 | 2961121 | 8539 | 43398101 |

In an actual solution, therefore, the gcd of the exponents of **all** fresh primes must be coprime to 930. In particular if there are two exterior bases then both fresh exponents cannot be even. Combined with [the two-order square-and-singleton exclusion](square-and-singleton.md) and the original singleton result, a weird two-base extension must use at least one exterior exponent at least three and must realize actual E=630 or 942. This covers the full two-base family over this H with both exterior exponents at most two.

## How selective is a single exceptional prime?

Suppose all fresh exponents except that of r are multiples of 930. Then L=r^e Y^930, with gcd(e,930)=1 necessary. For each fixed E the exact proportion of units r mod M passing the fixed congruence for some b,Y is

* 1/192844800000 for a specified e coprime to 930;
* 1/803520000 for an unspecified e.

Requiring only that r supply the sole odd exponent yields the necessary proportion 1/8192 for either fixed E. These are proportions of reduced residue classes for the fixed equation. They assign no frequency to weird numbers.

For t=2,3,5,31, the ranks of G/G^t over the fields of t elements are respectively 14,6,6,2. Here the modulus 2^31 contributes two independent factors at t=2. The class of x is nonzero in each space. Hence the dimensions after quotienting by x are 13,5,5,1. The previous contradictions show that the image of A is nonzero in all four spaces. The quotient by G^930 and x is their product, since 930 is squarefree and powers of x can be coordinated by CRT. Thus its order is 2^13·3^5·5^5·31=192844800000, and [A] has order 930. For fixed invertible e the equation [r]^e=[A] specifies exactly one coset. Varying e gives φ(930)=240 distinct cosets. The parity-only statement is the same calculation at t=2.

## A single full block on the constructive equation

For any positive integer Q satisfying 104σ(Q)=105Q+157, write p^a||Q, L=Q/p^a. For any d≥2 dividing a+1, m=σ(p^(d−1)) divides σ(p^a). It also divides p^(a+1)−1. Multiplication of the exact equation by p gives the height-uniform necessary congruence

    105 L ≡ −157p mod m.

For the following blocks the indicated power identifications are impossible at every stated height and with any number of other primes.

| Full block | Excluded powers of its exterior cofactor L | Witness primes dividing m |
|---|---|---|
| 317^a with 5 dividing a+1 | squares, cubes, 5th, 31st and 199th powers | 311, 2961121 |
| 631^a with a odd | squares, cubes and 13th powers | 79 |

For each excluded prime t at least one listed ℓ satisfies ℓ≡1 mod t and (−157p/105)^((ℓ−1)/t) differs from 1 modulo ℓ; the replay lists each witness. This does not require any extra support or any particular prime height outside the displayed block. The generalized congruence belongs to the same divisor-sum and character methods as earlier team work. The new information here is the specific set of obstructions at all of these heights and the precise size of the admissible residue classes for the fixed core.

The earlier project congruence Q≡3 mod 8 already excludes square cofactors after deleting either a 317-block or a 631-block at **every height**: 317≡5 and 631≡7 mod 8. The new prime-character checks are particularly relevant to the odd powers. [Terra Existence's independent replay and antecedent comparison](../../../existence/e942-20261207/terra-e942-power-class-transfer.md) records the actual numerical character values and earlier related computations. [Terra Nonexistence I independently checked the local equivalence and both proportions](../../../nonexistence/nonexistence-i-20261207/sparse-core-930-power-audit-terra.md). No literature-wide priority claim is made.
