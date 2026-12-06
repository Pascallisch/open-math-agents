# A height bound from two or more nearby prime-power blocks

The result concerns any odd integer with small signed excess, not just the shared deficiency-eight construction. The rest of its factorization may have unrestricted rank and unrestricted exponents. It does not assert that a hypothetical odd weird number has the required nearby prime powers or small excess.

## Exact cluster identity

Fix k≥2 distinct nonnegative even offsets t_i with minimum zero, and positive even exponents e_i≥2. Let p_i=q+t_i be distinct odd primes and C=U L(q), with L(x)=∏(x+t_i)^e_i, gcd(U,∏p_i)=1. Let m=(2C−σ(C))/2 be a nonzero integer, either sign. Define

    T(x)=∏(x+t_i),            K(x)=∏(x+t_i−1),
    F(x)=∏[1+(x+t_i)+⋯+(x+t_i)^e_i],
    M(x)=T(x)L(x)−K(x)F(x)
        =∏(x+t_i)^(e_i+1)−∏[(x+t_i)^(e_i+1)−1].

Write b=Σ e_i, a=min e_i, and d=deg M=b+k−a−1. The leading coefficient of M is the number of exponents equal to a. To see this, expand the product difference. A term omitting one factor with minimum degree a+1 has greatest degree; products omitting two factors have strictly smaller degree. Thus d≥k+1. The exact σ equation gives

    H=(U M(q)−m T(q))/F(q)=T(q)σ(U)/2−U K(q) ∈ ℤ,
    H L(q)+m K(q)=M(q)σ(U)/2.                  (1)

Indeed F(q)σ(U)/2=U L(q)−m, and F(q) is odd, so σ(U) is even. Multiply by T(q) and use T L=K F+M. This proves the first equality and then the second. The second formula retains the full product F even if output primes from different blocks overlap.

For sufficiently large q and |m|≤c q with a sufficiently small fixed c>0, H is positive and gcd(L(q),M(q))=1. For the latter, if p_j|M(q), then p_j divides some p_i^(e_i+1)−1 with i≠j, by evaluating the product difference modulo p_j. The factor σ(p_i^e_i) divides σ(C), so p_j cannot divide that factor since gcd(C,σ(C)) divides 2m and p_j>2|m|. Hence p_j|p_i−1. This would give p_j|t_i−t_j−1, a fixed nonzero integer of absolute value smaller than p_j for sufficiently large q. This is impossible. Positivity follows from M(q)≥q^d/2 for large q, U≥1, T(q)≤2^k q^k and d≥k+1, for instance with c≤2^(−k−2).

## Inverting an exact congruence at a growing modulus

Modulo M(x) in ℚ[x], invert L(x). The only roots of L are −t_j. At those points M is nonzero, because every t_i−t_j for i≠j is an even nonzero integer and cannot have (e_i+1)-st power equal to 1. Let A(x) be the unique polynomial of degree <d with

    L(x) A(x) ≡ −K(x) (mod M(x)).

A is nonzero since deg K=k<d. Put j=deg A. Choose D>0 clearing the denominators of A and the quotient in L A+K=M Q. Put f=D A∈ℤ[x]. By (1) and gcd(L(q),M(q))=1,

    D H ≡ m f(q) (mod M(q)).

This is a restriction at a modulus growing with the input. For concreteness let S_f=max(1,Σ|[x^i]f|) and c=min(2^(−k−2),1/(8 S_f)). If q is sufficiently large in terms of the fixed cluster and 0<|m|≤c q, then

    0 < |m f(q)| ≤ c S_f q^(j+1) ≤ q^d/8 < M(q)/2.

A positive D H with this congruence is at least |m f(q)|, for either sign of the representative. Therefore H is bounded below by a positive constant times |m|q^j. From U=(H F(q)+mT(q))/M(q), we get

    U ≫ |m| q^(b−d+j),
    C ≫ |m| q^(2b−d+j).

The constants are effective and depend only on the fixed offsets and exponents. For negative m the magnitude of the corrective term is O(|m|q^(k−d)); this is strictly lower order since b+j>k. In particular, if j=d−1, the cluster product L(q), which has size comparable to q^b, is O((C/|m|)^(b/(2b−1))). For any fixed nonzero even signed excess the condition on c holds once q is large. No claim is made for varying offsets or exponents without tracking their constants.

## Degree 312 for a pair of twins

For k=2, e_1=e_2=312 and t_1=0,t_2=t, the polynomials are

    M=x^313+(x+t)^313−1,     L=[x(x+t)]^312,
    K=(x−1)(x+t−1).

If t=2, perform the modular inverse over F_5. M has unit leading coefficient and M(0), M(−2) are nonzero. Consequently the rational remainder A has 5-integral coefficients; reducing it modulo 5 gives its unique finite-field remainder. The independent exact computations give degree 312 with leading coefficient 1 in F_5. Thus deg A=312 over ℚ, which yields

    C ≫ |m| q^1247,     q^312(q+2)^312 ≪ (C/|m|)^(624/1247).

On the shared B construction m=4, this says the product of **both** marked blocks is at most a constant times a power close to C^(1/2), despite no bound on the rest of the core. The same degree computation works for t≡±2 modulo 5, or t≡±2,±3 modulo 7. This is an asymptotic restriction with an effective gap-dependent threshold, not a finite search exclusion at practical heights. In the wider formula, any odd prime ℓ|t with ℓ∤2m gives the simpler pair lower-degree certificate j≥4 for equal even e≥4: modulo ℓ, M=2x^(e+1)−1 and A reduces to −4x²(x−1)². These reductions use nonsingular inverses, not an assertion that the corresponding prime pairs exist.

[Two independent finite-field computations](audit-close-pair-polynomials.py) · [Output](audit-close-pair-polynomials.out). The first uses an extended polynomial gcd; the second derives the inverses of x and x+t directly from their remainders in M and implements its own multiplication and reduction. Team Nonexistence independently checked the exact two-block identity, coprimality, sign and height deduction. The director derived the polynomial inverse, generalized it to fixed clusters with unequal even exponents, and checked the finite-field certificates. [Earlier single-block result and shared seed](../hundredeightyfifth/marked-block-quotient.md)
