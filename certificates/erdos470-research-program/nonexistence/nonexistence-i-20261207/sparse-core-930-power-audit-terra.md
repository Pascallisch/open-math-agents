# Sparse-core unit-power obstruction at E=630 and 942

Nonexistence I independent arithmetic audit, 7 December 2026. The director supplied the fixed congruence and the proposed 930 and exceptional-prime conclusions. This note concerns the specified fixed V,x from `actual-excess-directive/angular/order/physical-core-all-heights.md`, not arbitrary odd weird numbers. The accompanying `check-sparse-power-residues-terra.py` independently verifies the factorization, primalities of its listed factors by trial division, local characters and the odd-primary generator conditions using integer arithmetic. It does not search for witnesses.

Let

    V=3²·5·7·317⁴·967·991·997·1033·1051·1087·1951·68311·173592403,
    x=88494327859513,  S=σ(V),  M=S/6.

The verifier confirms gcd(S,2V)=6 and

    M=2³¹·11⁴·13·17·31·47·61·263·311·499·8539·2961121·43398101.

Both x and 2V/6 are units modulo M. For E∈{630,942}, put

    A_E=−(E/6)(2V/6)^(−1) mod M.

The exact congruence

    x^b Y^k ≡ A_E (mod M),  b≥1, Y∈(Z/MZ)×,                   (1)

is solvable if and only if gcd(k,930)=1. This is a unit-group statement; Y is not asserted to arise from a product of fresh primes or to satisfy the full divisor-sum equality.

## Necessity

If 2|k, E=630 is impossible modulo 8 because x≡1 and A_630≡5; for E=942, x is a quadratic residue and A_942 a nonresidue modulo 11. If 3|k, x is a cube but A_630 is not modulo 8539; x is a cube but A_942 is not modulo 499.

For q=5 or 31, the indicated q-th power characters require the following incompatible residues for the one *shared* exponent b:

    q     E       modulus       required b mod q
    5     630     11            4
    5     630     31            0
    5     942     11            1
    5     942     31            0
    31    630     311           11
    31    630     2961121       29
    31    942     311           8
    31    942     2961121       28.

The table checks pow(x,(ℓ−1)/q,ℓ) and pow(A_E,(ℓ−1)/q,ℓ) directly, and determines the unique b modulo q; no discrete logarithm oracle is needed.

## Sufficiency and the common exponent

The prime divisors of φ(M) outside {2,3,5,31} are {11,23,83,131,199,1423,433981}. Each appears in exactly one odd prime-power unit-group component. For each such q and that component of order φ, the verifier checks x^(φ/q)≠1. Thus x generates its entire q-primary projection. If gcd(k,930)=1, then on every q-primary component for q|k one can choose b to make A_E x^(−b) a k-th power. The required congruences on b involve pairwise coprime q-powers, so CRT supplies one common positive b. On each prime-power unit component, the primary factors at 2,3,5,31 admit exponentiation by k as an automorphism. The same holds for every primary factor whose prime does not divide k. On the 2³¹ component it is also an automorphism because k is odd. Solve the local root equations and combine the roots by CRT. This establishes the converse for arbitrary positive k, including higher q-adic powers.

For an actual N=Vx^b times a nonempty fresh exterior product whose exponents all share k, write that product as Y^k. Since σ(V)|σ(N), the exact excess equation yields (1). Also gcd(E,M)=2, so any odd exterior prime dividing M would divide both N and σ(N), hence E, a contradiction; Y is indeed a unit. Therefore the gcd of all exterior exponents cannot be divisible by 2, 3, 5 or 31. This applies at every exterior rank and height, conditional on an actual E=630 or 942 solution with this fixed core.

## One exceptional exterior prime

Let G=(Z/MZ)×. In the squarefree-exponent quotient G/G^930, the dimensions for 2,3,5,31 are 14,6,6,2; the 2³¹ component contributes two of the fourteen 2-dimensions. The projection of x is nonzero in each prime component. Quotient further by ⟨x⟩: the dimensions become 13,5,5,1, so the index is

    2¹³·3⁵·5⁵·31 = 192844800000.

The necessity checks show that each A_E projects nontrivially in every component. If one fresh prime has exponent e and all other fresh exponents are divisible by 930, the congruence is possible only when gcd(e,930)=1. For a fixed such e exactly one coset of G/(G^930⟨x⟩) is allowed, a proportion 1/192844800000. As e ranges over the φ(930)=240 units modulo 930, the allowed cosets are distinct because every primary projection of A_E is nonzero; the union has proportion 1/803520000. If only the parity condition is imposed, the analogous proportion is 1/2¹³=1/8192.

These fractions count unit residue classes in a necessary local test. They are not densities of actual primes satisfying all other constraints, solutions of σ(N)=2N+E, or weird-number witnesses.
