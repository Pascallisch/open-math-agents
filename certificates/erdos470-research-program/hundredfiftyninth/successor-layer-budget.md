# Cyclotomic output budgets and overlapping factors

Let U=∏p^e be an actual odd integer and λ an odd prime. Put u_p=v_λ(e+1). For each j>=1 and each p with u_p>=j, the distinct cyclotomic labels Φ_(λ^h)(p), j<=h<=u_p, occur in sigma(p^e). Every prime factor other than λ has order exactly λ^h modulo that prime, hence is 1 mod λ^h and in particular 1 mod λ^j. The λ valuation of each label is exactly one when p=1 mod λ, and zero otherwise. Since

    Φ_(λ^h)(p)=1+p^(λ^(h−1))+...+p^((λ−1)λ^(h−1))
                  > p^φ(λ^h),

the product of all these labels after stripping those λ factors divides the part of sigma(U) supported on primes 1 mod λ^j, and, whenever at least one block is present, is strictly greater than

    ∏_(p:u_p>=j) p^(λ^u_p−λ^(j−1)) /
                     λ^((u_p−j+1)·1_(p=1 mod λ)).

If there are no such blocks, both products are 1. This holds for arbitrary exponents e, not only pure prime-power successors: the indicated pure powers λ^h still divide e+1. Products are taken with multiplicity across blocks and layers.

For the exact precursor inverse B sigma(U)=H=r−1+k r^a, define T_j as the factor of H supported on primes 1 mod λ^j. The stripped layer product divides T_j. In particular every input p with u_p>=j satisfies

    p^φ(λ^j) < λ T_j.                                    (1)

If T_j=1 no such block exists. This is an exact finite-support restriction for fixed, factored H; it does not give a uniform rank bound when r,k and H move. In particular it does not establish a precursor equality.

## Controls and shared-output caveat

For U=31^8·41², the layers are

    Φ3(31)=3·331,  Φ9(31)=3·3637·81343,  Φ3(41)=1723.

At j=1 the stripped product is 168723959195683 and 9 times this exceeds U by 84805798822826. At j=2 the stripped product is 295844491 and 3 times it exceeds 31^6 by 29792. These are exact checks of the strict bound.

Distinct λ labels must be combined by multiplying the stripped layer factors *before* taking a union-supported budget, with each output valuation counted once in that union. They need not be coprime. For U=67²·47⁴,

    Q3=Φ3(67)/3=1519=7²·31,
    Q5=Φ5(47)=4985761=11·31·14621,
    sigma(U)=3Q3Q5=22720112877.

The artificial integer J=sigma(U)/31=732906867 is divisible by Q3 and Q5 separately but not by Q3Q5=7573370959. It therefore passes separate divisibility checks while failing the genuine joint budget; the second required copy of 31 matters. J is a numerical separator, not a claimed sigma or precursor.

## General odd cyclotomic labels

For any odd d>1, if ℓ|Φ_d(p) and ℓ∤d then ord_ℓ(p)=d, so ℓ=1 mod d. If ℓ|d, write d=uℓ^h with ℓ∤u. The cyclotomic reduction and LTE give u=ord_ℓ(p)|ℓ−1 and v_ℓ(Φ_d(p))=1. Consequently ℓ is the largest prime factor P(d) of d, and at most one such exceptional factor occurs. After stripping it when present, all prime factors are 1 mod d. Moreover

    Φ_d(p) > (p−1)^φ(d),

because every primitive dth root ζ is different from 1 and |p−ζ|>p−1. Hence the stripped factor is strictly greater than (p−1)^φ(d)/P(d). Distinct labels d dividing successor lengths give disjoint cyclotomic factors, though their numerical prime factors can overlap as above.

The actual composite-label control is Φ21(23)=7·43·170689·408030421. The exceptional 7 has ord_7(23)=3=21/7; the other three prime factors are all 1 mod 21. `python3 successor-layer-budget.py` verifies these factorizations, primality by trial division and the two strict inequalities with exact integers. It does not establish an actual precursor.
